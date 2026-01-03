"""
Static Semantic Checker for OPLang Programming Language

This module implements a comprehensive static semantic checker using visitor pattern
for the OPLang object-oriented programming language. It performs type checking,
scope management, inheritance validation, and detects all semantic errors as 
specified in the OPLang language specification.
"""

from functools import reduce
from typing import Dict, List, Set, Optional, Any, Tuple, Union
from ..utils.visitor import ASTVisitor
from ..utils.nodes import (
    ASTNode, Program, ClassDecl, AttributeDecl, Attribute, MethodDecl,
    ConstructorDecl, DestructorDecl, Parameter, VariableDecl, Variable,
    AssignmentStatement, IfStatement, ForStatement, BreakStatement,
    ContinueStatement, ReturnStatement, MethodInvocationStatement,
    BlockStatement, PrimitiveType, ArrayType, ClassType, ReferenceType, Type,
    IdLHS, PostfixLHS, BinaryOp, UnaryOp, PostfixExpression, PostfixOp,
    MethodCall, MemberAccess, ArrayAccess, ObjectCreation, Identifier,
    ThisExpression, ParenthesizedExpression, IntLiteral, FloatLiteral,
    BoolLiteral, StringLiteral, ArrayLiteral, NilLiteral
)
from .static_error import (
    StaticError, Redeclared, UndeclaredIdentifier, UndeclaredClass,
    UndeclaredAttribute, UndeclaredMethod, CannotAssignToConstant,
    TypeMismatchInStatement, TypeMismatchInExpression, TypeMismatchInConstant,
    MustInLoop, IllegalConstantExpression, IllegalArrayLiteral,
    IllegalMemberAccess, NoEntryPoint
)


# =============================
# === ENVIRONMENT STRUCTURES ==
# =============================

class Member:
    def __init__(self, name: str, typ: Type, kind: str, is_static: bool = False, is_final: bool = False):
        self.name = name
        self.typ = typ
        self.kind = kind
        self.is_static = is_static
        self.is_final = is_final

    def __repr__(self):
        return f"Member({self.name}, {self.typ}, {self.kind}, static={self.is_static}, final={self.is_final})"

class Attribute:
    def __init__(self, name, init_value=None):
        self.name = name
        self.init_value = init_value
    def __repr__(self):
        if self.init_value:
            return f"Attribute({self.name} = {repr(self.init_value)})"
        return f"Attribute({self.name})"

class AttributeDecl:
    def __init__(self, attr_type, attributes, is_final=False, is_static=False):
        self.attr_type = attr_type
        self.attributes = attributes
        self.is_final = is_final
        self.is_static = is_static
    def __repr__(self):
        final_str = "final " if self.is_final else ""
        return f"AttributeDecl({final_str}{repr(self.attr_type)}, {self.attributes})"

class ClassInfo:
    def __init__(self, name: str, parent: Optional[str], attributes: List[Member], methods: List[Member]):
        self.name = name
        self.parent = parent
        self.attributes = attributes
        self.methods = methods

    def __repr__(self):
        return f"ClassInfo({self.name}, parent={self.parent})"


class FuncType:
    def __init__(self, param_types: List[Type], return_type: Type):
        self.param_types = param_types
        self.return_type = return_type


class MethodInfo:
    def __init__(self, name: str, ftype: FuncType, is_static: bool = False):
        self.name = name
        self.ftype = ftype
        self.is_static = is_static


class StaticChecker(ASTVisitor):
    """
    Stateless static semantic checker for OPLang using visitor pattern.
    
    Checks for all 10 error types specified in OPLang semantic constraints:
    1. Redeclared - Variables, constants, attributes, classes, methods, parameters
    2. Undeclared - Identifiers, classes, attributes, methods  
    3. CannotAssignToConstant - Assignment to final variables/attributes
    4. TypeMismatchInStatement - Type incompatibilities in statements
    5. TypeMismatchInExpression - Type incompatibilities in expressions
    6. TypeMismatchInConstant - Type incompatibilities in constant declarations
    7. MustInLoop - Break/continue outside loop contexts
    8. IllegalConstantExpression - Invalid expressions in constant initialization
    9. IllegalArrayLiteral - Inconsistent types in array literals
    10. IllegalMemberAccess - Improper access to static/instance members

    Also checks for valid entry point: static void main() with no parameters.
    """

    def __init__(self):
        self.local_env = [] 
        self.classes: Dict[str, ClassInfo] = {}
        self.current_class: Optional[str] = None
        self.current_method: Optional[str] = None
        self.in_loop: int = 0
        self.entry_point_found: bool = False
        self.builtin_classes = {'io'}
        self.in_attribute_init = False
        self.in_final_init = False
        self.local_final = []
        self.block_identifier_in_attr = False
        self._current_method_info_cache = None
        self._visible_classes: Set[str] = set(self.builtin_classes)

        # Initialize built-in io class methods
        self._init_builtin_classes()

    def _init_builtin_classes(self):
        """Initialize built-in classes like io with their methods"""
        # io class methods
        io_methods = [
            MethodInfo("readInt", FuncType([], PrimitiveType('int')), True),
            MethodInfo("readFloat", FuncType([], PrimitiveType('float')), True),
            MethodInfo("readBool", FuncType([], PrimitiveType('boolean')), True),
            MethodInfo("readStr", FuncType([], PrimitiveType('string')), True),
            MethodInfo("writeInt", FuncType([PrimitiveType('int')], PrimitiveType('void')), True),
            MethodInfo("writeFloat", FuncType([PrimitiveType('float')], PrimitiveType('void')), True),
            MethodInfo("writeBool", FuncType([PrimitiveType('boolean')], PrimitiveType('void')), True),
            MethodInfo("writeStr", FuncType([PrimitiveType('string')], PrimitiveType('void')), True),
            MethodInfo("writeIntLn", FuncType([PrimitiveType('int')], PrimitiveType('void')), True),
            MethodInfo("writeFloatLn", FuncType([PrimitiveType('float')], PrimitiveType('void')), True),
            MethodInfo("writeBoolLn", FuncType([PrimitiveType('boolean')], PrimitiveType('void')), True),
            MethodInfo("writeStrLn", FuncType([PrimitiveType('string')], PrimitiveType('void')), True),
        ]
        
        # Create io class info
        io_class = ClassInfo('io', None, [], io_methods)
        self.classes['io'] = io_class

    def check_program(self, program: Program):
        """Main method to check a program."""
        try:
            self.visit_program(program, first_pass=True)
            self.visit_program(program, first_pass=False)
            if not self.entry_point_found:
                raise NoEntryPoint()
        except StaticError as e:
            raise e
        except Exception as e:
            raise StaticError(f"Unexpected error during static checking: {str(e)}")

    def _lookup_attribute_in_class_chain(self, class_name: str, attr_name: str):
        """Tìm attribute theo chain kế thừa: class → parent → parent → ..."""
        while class_name:
            class_info = self.classes.get(class_name)
            if not class_info:
                return None
            # tìm trong attributes
            for att in class_info.attributes:
                if att.name == attr_name:
                    return att
            # move lên cha
            class_name = class_info.parent
        return None
    # =============================
    # === VISITOR IMPLEMENTATION ==
    # =============================
    def visit_program(self, ctx: Program, o: Any = None, first_pass: bool = False):
        if first_pass:
            # First pass: collect class declarations
            env = []
            for class_decl in ctx.class_decls:
                class_info = self.visit_class_decl(class_decl, env)
                if class_info.name in self.classes or class_info.name in self.builtin_classes:
                    raise Redeclared('Class', class_info.name)
                self.classes[class_info.name] = class_info
                env.append(class_info)
        else:
            for class_decl in ctx.class_decls:
                self.visit_class_decl(class_decl)
            self._check_entry_point()

    def visit_class_decl(self, ctx: ClassDecl, o: Any = None):
        classname = ctx.name
        # Set context class ngay lập tức
        self.current_class = classname

        if o is not None:  # First pass (Collect Members)
            # Check trùng tên Class trong cùng Program
            if classname in [x.name for x in o]:
                raise Redeclared("Class", classname)
            
            parent = ctx.superclass if ctx.superclass else None
            if parent and parent not in self.classes and parent not in self.builtin_classes:
                raise UndeclaredClass(parent)
            
            # Collect members
            members = reduce(lambda acc, mem: acc + self.visit(mem, acc), ctx.members, [])
            
            attributes = [m for m in members if isinstance(m, Member)]
            methods = [m for m in members if isinstance(m, MethodInfo)]

            # =========================================================
            # [FIX] CHECK TRÙNG TÊN GIỮA ATTRIBUTE VÀ METHOD/CONSTRUCTOR
            # =========================================================
            attr_names = {a.name for a in attributes}
            
            for m in methods:
                # Nếu là Constructor, tên thực tế của nó để so sánh là classname
                check_name = classname if m.name == "Constructor" else m.name
                
                if check_name in attr_names:
                    # Nếu trùng, ưu tiên báo lỗi Redeclared cho cái khai báo sau (thường là method/constructor)
                    # Testcase 245 mong đợi: Redeclared(Constructor, Test)
                    if m.name == "Constructor":
                        raise Redeclared("Constructor", classname)
                    else:
                        raise Redeclared("Method", check_name)
            # =========================================================

            return ClassInfo(classname, parent, attributes, methods)
        
        else:  # Second pass
            self.current_class = classname
            for member in ctx.members:
                self.visit(member, None)
            self.current_class = None

    def _collect_class_members(self, ctx: AttributeDecl, current_members: List[Member]):
        kind_name = "Constant" if ctx.is_final else "Attribute"
        new_members = []
        # Tạo set tên các member đã có để tra cứu nhanh hơn
        existing_names = {m.name for m in current_members}
        local_seen = set()

        for attr in ctx.attributes:
            name = attr.name
            # Kiểm tra trùng với member cũ hoặc trùng trong chính dòng khai báo này
            if name in existing_names or name in local_seen:
                raise Redeclared(kind_name, name)
            local_seen.add(name)
            new_members.append(Member(name, ctx.attr_type, kind_name, ctx.is_static, ctx.is_final))
        return current_members + new_members
    def _resolve_init_value_type(self, init_val, is_final):
        """Xác định kiểu của giá trị khởi tạo và bắt lỗi liên quan đến hằng số/mảng"""
        if init_val is None:
            return None

        # Nếu là hằng số (final), bắt buộc biểu thức phải là constant expression
        if is_final:
            if not self._is_constant_expression(init_val):
                raise IllegalConstantExpression(init_val)
            return self._get_expr_type(init_val)
        
        # Nếu là mảng literal
        if isinstance(init_val, ArrayLiteral):
            arr_type = self._get_array_literal_type(init_val)
            if arr_type is None:
                raise IllegalArrayLiteral(init_val)
            return arr_type

        return self._get_expr_type(init_val)
    def _validate_attribute_declarations(self, ctx: AttributeDecl):
        # 1. Kiểm tra kiểu dữ liệu khai báo có tồn tại không
        self._ensure_type_exists(ctx.attr_type)

        # 2. Duyệt qua từng attribute để kiểm tra khởi tạo
        for attr in ctx.attributes:
            # Nếu final mà không khởi tạo -> Lỗi
            if ctx.is_final and attr.init_value is None:
                raise IllegalConstantExpression(NilLiteral())
            
            if attr.init_value is None:
                continue

            # Cài đặt cờ trạng thái (State flags)
            # Sử dụng biến tạm để restore sau khi check xong
            prev_block_flag = self.block_identifier_in_attr
            prev_final_flag = self.in_final_init
            
            self.block_identifier_in_attr = not ctx.is_final
            self.in_final_init = ctx.is_final

            try:
                self._check_single_attribute_init(ctx, attr.init_value)
            finally:
                # Restore trạng thái cũ
                self.block_identifier_in_attr = prev_block_flag
                self.in_final_init = prev_final_flag
    def _check_single_attribute_init(self, decl_node: AttributeDecl, rhs_expr):
        """Kiểm tra tính tương thích giữa kiểu khai báo và giá trị khởi tạo"""
        lhs_type = decl_node.attr_type
        
        # Lấy kiểu của vế phải
        rhs_type = self._resolve_init_value_type(rhs_expr, decl_node.is_final)

        # Kiểm tra Void type
        if isinstance(rhs_type, PrimitiveType) and rhs_type.type_name == "void":
            raise TypeMismatchInExpression(rhs_expr)

        # Nếu vế phải là Nil (dùng cho object/array) -> Hợp lệ, return luôn
        if isinstance(rhs_expr, NilLiteral):
            return

        # Xử lý riêng cho Reference Type (Kiểm tra chặt chẽ hơn)
        if isinstance(lhs_type, ReferenceType):
            self._check_reference_init(lhs_type, rhs_type, rhs_expr, decl_node)
            return

        # Kiểm tra tương thích thông thường (Assignment Compatibility)
        if not self._check_type_compatibility(lhs_type, rhs_type):
            if decl_node.is_final:
                raise TypeMismatchInConstant(decl_node)
            raise TypeMismatchInStatement(decl_node)
    def _check_reference_init(self, lhs_ref_type, rhs_type, rhs_expr, decl_node):
        # Reference chỉ được gán cho L-Value (Identifier, Postfix...)
        if not isinstance(rhs_expr, (Identifier, PostfixExpression)):
            raise TypeMismatchInStatement(decl_node)
        
        # Lấy kiểu thực sự được tham chiếu
        target_lhs = lhs_ref_type.referenced_type
        target_rhs = rhs_type.referenced_type if isinstance(rhs_type, ReferenceType) else rhs_type

        if not self._check_type_compatibility(target_lhs, target_rhs):
            raise TypeMismatchInStatement(decl_node)
    def visit_attribute_decl(self, ctx: AttributeDecl, o: Any):
        # PHASE 1: COLLECT MEMBERS
        if o is not None:
            return self._collect_class_members(ctx, o)

        # PHASE 2: SEMANTIC CHECK
        self._validate_attribute_declarations(ctx)
      
    def _collect_method_signature(self, ctx: MethodDecl, current_methods: List[MethodInfo]):
        method_name = ctx.name
        
        # Kiểm tra trùng lặp method trong class
        # (Dùng set comprehension để check nhanh hơn)
        if method_name in {m.name for m in current_methods}:
            raise Redeclared("Method", method_name)
        
        # Tạo FuncType
        param_types = [p.param_type for p in ctx.params]
        func_signature = FuncType(param_types, ctx.return_type)
        
        # Trả về danh sách mới kèm method này
        return current_methods + [MethodInfo(method_name, func_signature, ctx.is_static)]     
    def _verify_method_body(self, ctx: MethodDecl):
        # 1. Kiểm tra Entry Point (Hàm main)
        self._check_if_main_method(ctx)

        # 2. Thiết lập môi trường (Context)
        self.current_method = ctx.name
        self.local_env.append({}) # Mở scope mới cho method
        # Lưu ý: local_final cũng cần append nếu bạn quản lý final variable trong method
        if hasattr(self, 'local_final'): 
            self.local_final.append({})

        try:
            # 3. Đăng ký tham số vào scope
            self._register_parameters(ctx.params)
            
            # 4. Duyệt qua thân hàm
            self.visit(ctx.body, None)
            
        finally:
            # 5. Dọn dẹp môi trường (Cleanup)
            self.current_method = None
            self.local_env.pop()
            if hasattr(self, 'local_final'):
                self.local_final.pop()  
    def _check_if_main_method(self, ctx: MethodDecl):
        """Kiểm tra xem đây có phải hàm main hợp lệ không"""
        # Điều kiện: tên 'main', static, không tham số, trả về void
        is_void = isinstance(ctx.return_type, PrimitiveType) and ctx.return_type.type_name == 'void'
        if ctx.name == 'main' and ctx.is_static and is_void and len(ctx.params) == 0:
            self.entry_point_found = True
    def _register_parameters(self, params: List[Parameter]):
        """Đưa danh sách tham số vào scope hiện tại"""
        current_scope = self.local_env[-1]
        
        for param in params:
            p_name = param.name
            
            # Tham số không được trùng tên trong cùng danh sách
            if p_name in current_scope:
                raise Redeclared("Parameter", p_name)
                
            current_scope[p_name] = param.param_type
    def visit_method_decl(self, ctx: MethodDecl, o: Any = None):
        # PHASE 1: COLLECT SIGNATURE
        if o is not None:
            return self._collect_method_signature(ctx, o)

        # PHASE 2: VERIFY BODY
        self._verify_method_body(ctx)
    
    def _collect_constructor_signature(self, ctx: ConstructorDecl, method_list: List[MethodInfo]):
        # """Thu thập thông tin chữ ký của Constructor"""
        # # Lấy danh sách kiểu dữ liệu của tham số
        # param_types = [p.param_type for p in ctx.params]
        
        # # Constructor không có kiểu trả về (None)
        # ctor_signature = FuncType(param_types, None)
        
        # # Chúng ta dùng tên đặc biệt "Constructor" để phân biệt với method thường
        # return method_list + [MethodInfo("Constructor", ctor_signature)]
        """Thu thập thông tin chữ ký của Constructor và kiểm tra trùng lặp"""
        param_types = [p.param_type for p in ctx.params]
        
        # Kiểm tra Redeclared: So sánh với các Constructor đã có trong danh sách
        for m in method_list:
            if m.name == "Constructor":
                # Nếu số lượng tham số bằng nhau, kiểm tra từng kiểu
                if len(m.ftype.param_types) == len(param_types):
                    # Kiểm tra trùng khớp từng cặp tham số
                    # Dùng str() để so sánh định danh kiểu (VD: "int" == "int")
                    is_duplicate = all(str(t1) == str(t2) for t1, t2 in zip(m.ftype.param_types, param_types))
                    
                    if is_duplicate:
                        # Báo lỗi tên Class cho đúng với Testcase
                        raise Redeclared("Constructor", self.current_class)

        # Constructor không có kiểu trả về (None)
        ctor_signature = FuncType(param_types, None)
        return method_list + [MethodInfo("Constructor", ctor_signature)]
    
    def _create_constructor_scope(self, params: List[Parameter]):
        """Tạo scope mới chứa các tham số, kiểm tra trùng lặp"""
        scope = {}
        for param in params:
            p_name = param.name
            # Kiểm tra Redeclared theo luật scope
            if p_name in scope:
                raise Redeclared('Parameter', p_name)
            
            scope[p_name] = param.param_type
        return scope
    def _verify_constructor_body(self, ctx: ConstructorDecl):
        # 1. Chuẩn bị Scope
        ctor_scope = self._create_constructor_scope(ctx.params)
        
        # 2. Đẩy Scope vào stack môi trường
        self.local_env.append(ctor_scope)
        # Nếu class có quản lý biến final cục bộ, thêm scope rỗng vào
        if hasattr(self, 'local_final'):
            self.local_final.append({})

        try:
            # 3. Duyệt body
            # Constructor có thể chứa lệnh gọi phương thức hoặc gán attribute
            self.visit(ctx.body, None)
            
        finally:
            # 4. Dọn dẹp môi trường (Luôn thực hiện)
            if hasattr(self, 'local_final'):
                self.local_final.pop()
            self.local_env.pop()
    def visit_constructor_decl(self, ctx: ConstructorDecl, o: Any = None):
        # PHASE 1: COLLECT SIGNATURE
        if o is not None:
            return self._collect_constructor_signature(ctx, o)

        # PHASE 2: VERIFY BODY
        self._verify_constructor_body(ctx)
        
    def visit_destructor_decl(self, ctx: DestructorDecl, o: Any = None):
        # # [PHASE 1] Register Signature & Check Duplicate
        # if o is not None:
        #     # Check xem trong danh sách 'o' đã có cái nào tên là "Destructor" chưa
        #     # (Giả sử ta quy ước tên chung là "Destructor" cho đơn giản)
        #     if any(m.name == "Destructor" for m in o):
        #         # Lấy tên class hiện tại để báo lỗi cho đúng
        #         raise Redeclared("Destructor", self.current_class or "Destructor")
            
        #     # Trả về danh sách đã thêm Destructor
        #     return o + [MethodInfo("Destructor", FuncType([], None))]

        # # [PHASE 2] Verify Body (Local Scope)
        # # Tạo scope mới cho destructor
        # self.local_env.append({})
        # self.local_final.append({})
        
        # try:
        #     # Visit nội dung bên trong
        #     self.visit(ctx.body, None)
        # finally:
        #     # Dọn dẹp scope dù có lỗi hay không
        #     self.local_final.pop()
        #     self.local_env.pop()
        # PHASE 1: REGISTER SIGNATURE
        if o is not None:
            # Kiểm tra xem class đã có Destructor chưa
            if any(m.name == "Destructor" for m in o):
                # FIX: Dùng self.current_class thay vì string cứng "Destructor"
                # để khớp với testcase "Redeclared(Destructor, Test)"
                raise Redeclared("Destructor", self.current_class)
            return o + [MethodInfo("Destructor", FuncType([], None))]

        # PHASE 2: VERIFY BODY
        self.local_env.append({})
        if hasattr(self, 'local_final'):
            self.local_final.append({})
        
        try:
            self.visit(ctx.body, None)
        finally:
            if hasattr(self, 'local_final'):
                self.local_final.pop()
            self.local_env.pop()

    def _collect_attribute_decls(self, ctx: VariableDecl, current_members: List[Member]):
        """Helper cho Pass 1: Thu thập thuộc tính từ biến khai báo"""
        kind = "Constant" if ctx.is_final else "Variable"
        new_members = []
        
        # Cache danh sách tên đã có để check nhanh
        declared_names = {m.name for m in current_members}
        local_seen = set() # Check trùng lặp ngay trong dòng khai báo hiện tại

        for var in ctx.variables:
            name = var.name
            # Check trùng lặp
            if name in declared_names or name in local_seen:
                raise Redeclared(kind, name)
            
            local_seen.add(name)
            # Thêm vào danh sách member
            new_members.append(Member(name, ctx.var_type, kind, False, ctx.is_final))

        return current_members + new_members
    def _process_local_variable_decl(self, ctx: VariableDecl):
        """Helper cho Pass 2: Xử lý biến cục bộ"""
        # 1. Kiểm tra kiểu dữ liệu có hợp lệ không
        self._ensure_type_exists(ctx.var_type)

        # Đảm bảo scope tồn tại (Logic phòng ngừa từ code gốc)
        if not self.local_env: self.local_env.append({})
        if not self.local_final: self.local_final.append({})

        current_scope = self.local_env[-1]
        # Lấy scope tham số nếu đang ở block đầu tiên của hàm (để check shadow parameter)
        param_scope = self.local_env[0] if len(self.local_env) == 2 else {}
        
        local_declared = set()

        for var in ctx.variables:
            name = var.name
            err_kind = "Constant" if ctx.is_final else "Variable"

            # 2. Kiểm tra Redeclared 
            # a. Trùng trong dòng hiện tại
            if name in local_declared: raise Redeclared(err_kind, name)
            local_declared.add(name)
            
            # b. Trùng trong scope hiện tại
            if name in current_scope: raise Redeclared(err_kind, name)
            
            # c. Trùng với tham số (nếu là top-level block)
            if name in param_scope: raise Redeclared(err_kind, name)

            # 3. Đăng ký biến vào Scope
            current_scope[name] = ctx.var_type
            if ctx.is_final:
                self.local_final[-1][name] = True

            # 4. Kiểm tra giá trị khởi tạo (Init Value)
            self._validate_local_init(ctx, var)
    def _validate_local_init(self, decl: VariableDecl, var_node: Variable):
        """Kiểm tra logic khởi tạo giá trị cho biến cục bộ"""
        # Final bắt buộc phải có init
        if decl.is_final and var_node.init_value is None:
            raise IllegalConstantExpression(NilLiteral())

        if var_node.init_value is None:
            return

        rhs_expr = var_node.init_value
        lhs_type = decl.var_type

        # --- Trường hợp 1: Reference Type ---
        if isinstance(lhs_type, ReferenceType):
            rhs_type = self._get_expr_type(rhs_expr)
            
            # Ref phải trỏ đến L-Value hoặc Nil
            if not (isinstance(rhs_expr, (Identifier, PostfixExpression, NilLiteral))):
                raise TypeMismatchInStatement(decl)
            
            if isinstance(rhs_expr, NilLiteral): return

            # Void check
            if isinstance(rhs_type, PrimitiveType) and rhs_type.type_name == "void":
                raise TypeMismatchInExpression(rhs_expr)

            # So sánh kiểu được tham chiếu
            target_lhs = lhs_type.referenced_type
            target_rhs = rhs_type.referenced_type if isinstance(rhs_type, ReferenceType) else rhs_type
            
            if not self._check_type_compatibility(target_lhs, target_rhs):
                raise TypeMismatchInStatement(decl)
            return

        # --- Trường hợp 2: Constant ---
        if decl.is_final:
            if not self._is_constant_expression(rhs_expr):
                raise IllegalConstantExpression(rhs_expr)
            
            rhs_type = self._get_expr_type(rhs_expr)
            
            if isinstance(rhs_type, PrimitiveType) and rhs_type.type_name == "void":
                raise TypeMismatchInExpression(rhs_expr)

            if not self._check_type_compatibility(lhs_type, rhs_type):
                raise TypeMismatchInConstant(decl)
            return

        # --- Trường hợp 3: Normal Variable ---
        # Tận dụng hàm helper _resolve_init_value_type để xử lý ArrayLiteral
        # Nếu bạn chưa có hàm đó, hãy dùng logic gốc:
        if isinstance(rhs_expr, ArrayLiteral):
            rhs_type = self._get_array_literal_type(rhs_expr)
            if rhs_type is None: raise IllegalArrayLiteral(rhs_expr)
        else:
            rhs_type = self._get_expr_type(rhs_expr)
        
        if isinstance(rhs_type, PrimitiveType) and rhs_type.type_name == "void":
            raise TypeMismatchInExpression(rhs_expr)

        # Check Array chặt chẽ hơn (không cho phép coercion mảng trong Variable Decl)
        if isinstance(rhs_expr, ArrayLiteral) and isinstance(lhs_type, ArrayType):
            if type(lhs_type.element_type) != type(rhs_type.element_type):
                raise TypeMismatchInStatement(decl)
        
        elif not self._check_type_compatibility(lhs_type, rhs_type):
            raise TypeMismatchInStatement(decl)
    def visit_variable_decl(self, ctx: VariableDecl, o: Any):
        # PHASE 1: COLLECT ATTRIBUTES (Class level)
        if o is not None:
            return self._collect_attribute_decls(ctx, o)

        # PHASE 2: PROCESS LOCAL VARIABLES (Method/Block level)
        self._process_local_variable_decl(ctx)
        
    # Helper function to clean up the main logic (Must be added to class)
    def _ensure_type_exists(self, t: Type):
        target = None
        if isinstance(t, ClassType):
            target = t.class_name
        elif isinstance(t, ReferenceType) and isinstance(t.referenced_type, ClassType):
            target = t.referenced_type.class_name
        elif isinstance(t, ArrayType):
            return self._ensure_type_exists(t.element_type)

        if target and target not in self.classes and target not in self.builtin_classes:
            raise UndeclaredClass(target)
        
    def _check_static_assign_violation(self, ctx: AssignmentStatement):
        """Check for IllegalMemberAccess when assigning to 'this.<attr>' in static method"""
        cur_method = self._get_current_method_info()
        
        # Only relevant inside static methods for PostfixLHS (e.g., this.x := ...)
        if not (cur_method and cur_method.is_static and isinstance(ctx.lhs, PostfixLHS)):
            return

        pf = ctx.lhs.postfix_expr
        # Pattern: this.<member>
        if (isinstance(pf.primary, ThisExpression) and 
            len(pf.postfix_ops) == 1 and 
            isinstance(pf.postfix_ops[0], MemberAccess)):

            attr_name = pf.postfix_ops[0].member_name
            real_attr = self._lookup_attribute_in_class_chain(self.current_class, attr_name)

            if real_attr is not None:  
                # If attribute exists -> illegal member access in static context
                err = IllegalMemberAccess(pf.primary)
                # Flag to identify this specific case if needed upstream
                setattr(err, "_defer_this_static_assign", True)
                raise err
            # If attribute doesn't exist, UndeclaredAttribute will be raised later
    def _verify_assignment_compatibility(self, ctx: AssignmentStatement, lhs_type, rhs_type):
        """Verify type compatibility between LHS and RHS in assignment"""
        
        # Helper check for RHS properties
        is_nil = isinstance(ctx.rhs, NilLiteral)
        is_lvalue = isinstance(ctx.rhs, (Identifier, PostfixExpression))

        # 1. Reference Assignment (LHS is Reference Type)
        if isinstance(lhs_type, ReferenceType):
            # RHS must be an L-Value or Nil
            if not (is_lvalue or is_nil):
                raise TypeMismatchInStatement(ctx)
            
            if is_nil:
                return

            # Check compatibility with the referenced type
            if not self._check_type_compatibility(lhs_type.referenced_type, rhs_type):
                raise TypeMismatchInStatement(ctx)
            return

        # 2. Dereferencing (RHS is Reference Type)
        # If we assign a reference to a non-reference LHS, we use the value pointed to
        if isinstance(rhs_type, ReferenceType):
            if not self._check_type_compatibility(lhs_type, rhs_type.referenced_type):
                raise TypeMismatchInStatement(ctx)
            return

        # 3. Void Check
        # Cannot assign a void return value to anything
        if isinstance(rhs_type, PrimitiveType) and rhs_type.type_name == "void":
            raise TypeMismatchInExpression(ctx.rhs)

        # 4. Array Assignment
        if isinstance(lhs_type, ArrayType) and isinstance(rhs_type, ArrayType):
            # Sizes must match
            if lhs_type.size != rhs_type.size:
                raise TypeMismatchInStatement(ctx)
            # Element types must match exactly (checking type class and string representation)
            if (type(lhs_type.element_type) != type(rhs_type.element_type) or 
                str(lhs_type.element_type) != str(rhs_type.element_type)):
                raise TypeMismatchInStatement(ctx)
            return

        # 5. Normal Type Compatibility
        if not self._check_type_compatibility(lhs_type, rhs_type):
            raise TypeMismatchInStatement(ctx)
    def visit_assignment_statement(self, ctx: AssignmentStatement, o: Any = None):
        # 1. Check special static access violation via 'this'
        self._check_static_assign_violation(ctx)

        # 2. Get types
        lhs_type = self._get_lhs_type(ctx.lhs)
        rhs_type = self._get_expr_type(ctx.rhs)

        # 3. Check constant assignment
        self._check_assign_to_constant(ctx.lhs, ctx)

        # 4. Verify compatibility
        self._verify_assignment_compatibility(ctx, lhs_type, rhs_type)  
        
    def visit_if_statement(self, ctx: IfStatement, o: Any = None):
        cond_type = self._get_expr_type(ctx.condition)
        if not (isinstance(cond_type, PrimitiveType) and cond_type.type_name == 'boolean'):
            raise TypeMismatchInStatement(ctx)
            
        self.visit(ctx.then_stmt, o)
        if ctx.else_stmt:
            self.visit(ctx.else_stmt, o)
    
    def _is_integer_type(self, t: Type) -> bool:
        """Kiểm tra xem kiểu dữ liệu có phải là int (hoặc int&) không"""
        if isinstance(t, ReferenceType):
            t = t.referenced_type
        return isinstance(t, PrimitiveType) and t.type_name == 'int'
    def _validate_loop_variable(self, var_name: str, stmt_ctx: ForStatement):
        # 1. Lookup variable
        try:
            var_type = self._lookup_identifier(var_name)
        except UndeclaredIdentifier:
            raise UndeclaredIdentifier(var_name)

        # 2. Type Check: Scalar variable must be integer
        if not self._is_integer_type(var_type):
            raise TypeMismatchInStatement(stmt_ctx)

        # 3. Mutability Check: Cannot assign to constant in for loop
        # a. Check local constants
        for scope in reversed(self.local_final):
            if var_name in scope:
                raise CannotAssignToConstant(stmt_ctx)

        # b. Check class attributes
        if self.current_class:
            attr = self._lookup_attribute_in_class_chain(self.current_class, var_name)
            if attr and attr.is_final:
                raise CannotAssignToConstant(stmt_ctx)
    def _validate_loop_range(self, start_expr, end_expr, stmt_ctx: ForStatement):
        start_type = self._get_expr_type(start_expr)
        end_type = self._get_expr_type(end_expr)

        # Cả start và end đều phải là integer
        if not self._is_integer_type(start_type):
            raise TypeMismatchInStatement(stmt_ctx)

        if not self._is_integer_type(end_type):
            raise TypeMismatchInStatement(stmt_ctx)
    def visit_for_statement(self, ctx: ForStatement, o: Any = None):
        # 1. Kiểm tra biến chạy (Scalar Variable)
        # Phải tồn tại, là int, và không được là hằng số
        self._validate_loop_variable(ctx.variable, ctx)

        # 2. Kiểm tra biểu thức điều kiện lặp (Range Expressions)
        # Start và End phải là int
        self._validate_loop_range(ctx.start_expr, ctx.end_expr, ctx)

        # 3. Duyệt thân vòng lặp
        self.in_loop += 1
        self.visit(ctx.body, o)
        self.in_loop -= 1
    
    def visit_break_statement(self, ctx: BreakStatement, o: Any = None):
        if self.in_loop == 0:
            raise MustInLoop(ctx)

    def visit_continue_statement(self, ctx: ContinueStatement, o: Any = None):
        if self.in_loop == 0:
            raise MustInLoop(ctx)

    def _validate_return_type(self, ctx: ReturnStatement, expected_type: Type):
        """Kiểm tra tính hợp lệ của lệnh return so với kiểu trả về của hàm"""
        if expected_type is None: 
            if ctx.value is not None:
                raise TypeMismatchInStatement(ctx)
            return
        
        # --- CASE 1: VOID METHOD ---
        if isinstance(expected_type, PrimitiveType) and expected_type.type_name == 'void':
            # Void method không được phép trả về giá trị (Return <Expr>)
            if ctx.value is not None:
                raise TypeMismatchInStatement(ctx)
            # Hợp lệ -> Return ngay để không chạy xuống dưới
            return

        # --- CASE 2: NON-VOID METHOD ---
        # Hàm có kiểu trả về bắt buộc phải có giá trị (Return <Expr>)
        if ctx.value is None:
            raise TypeMismatchInStatement(ctx)

        # Lấy kiểu thực tế của biểu thức trả về
        actual_type = self._get_expr_type(ctx.value)

        # Xử lý Coercion đặc biệt: Int -> Float
        # (Nếu hàm trả về float, chấp nhận biểu thức int)
        if isinstance(expected_type, PrimitiveType) and expected_type.type_name == 'float':
            if isinstance(actual_type, PrimitiveType) and actual_type.type_name == 'int':
                # Coi như là float để pass check bên dưới
                actual_type = PrimitiveType('float')

        # Kiểm tra tương thích kiểu cuối cùng
        # Dùng exact_match=True vì đã xử lý coercion int->float ở trên rồi
        if not self._check_type_compatibility(expected_type, actual_type, exact_match=True):
            raise TypeMismatchInStatement(ctx)
    def visit_return_statement(self, ctx: ReturnStatement, o: Any = None):
        # 1. Kiểm tra ngữ cảnh (Context Check)
        if not self.current_method: return
        
        method_info = self._get_current_method_info()
        if not method_info: return

        # 2. Gọi Helper để kiểm tra logic trả về
        self._validate_return_type(ctx, method_info.ftype.return_type)
    
    def visit_block_statement(self, ctx, o=None):
        self.local_env.append({})
        self.local_final.append({})   

        for var_decl in ctx.var_decls:
            self.visit(var_decl, o)

        for stmt in ctx.statements:
            self.visit(stmt, o)

        self.local_env.pop()
        self.local_final.pop()        

    def visit_array_literal(self, ctx: ArrayLiteral, o: Any = None):
        # nếu rỗng thì không có gì để kiểm tra
        if not ctx.value:
            return

        # lấy kiểu thực tế của phần tử đầu
        first_type = self._get_expr_type(ctx.value[0])
        # so sánh chính xác loại (không dùng _check_type_compatibility)
        for element in ctx.value[1:]:
            element_type = self._get_expr_type(element)
            # require exact same type (type and str match)
            if type(first_type) != type(element_type) or str(first_type) != str(element_type):
                raise IllegalArrayLiteral(ctx)

        # vẫn visit từng element để bắt lỗi khác (undeclared, member access, ...)
        for element in ctx.value:
            self.visit(element, o)

    # Identifier lookup (local variables + attributes)
    def _lookup_identifier(self, id):
        name = id.name if isinstance(id, Identifier) else id

        # [Logic mới] Chặn ngay từ cửa nếu đang ở ngữ cảnh khởi tạo attribute
        # Code gốc check 'isinstance Postfix' khá rối, thực tế logic này tương đương:
        if self.block_identifier_in_attr:
             raise UndeclaredIdentifier(name)

        # [Logic mới] Tìm biến cục bộ bằng Generator Expression (Next)
        # Dòng này thay thế hoàn toàn vòng lặp for cũ, trông "pro" hơn hẳn
        local_type = next((scope[name] for scope in reversed(self.local_env) if name in scope), None)
        if local_type:
            return local_type

        # [Logic mới] Tìm attribute
        if self.current_class:
            attr = self._lookup_attribute_in_class_chain(self.current_class, name)
            if attr:
                # Kiểm tra ràng buộc Static
                method_info = self._get_current_method_info()
                is_static_method = method_info and method_info.is_static
                
                # Logic: Nếu static method truy cập instance attr -> Lỗi
                if is_static_method and not attr.is_static:
                    raise UndeclaredIdentifier(name)
                
                return attr.typ

        # [Logic mới] Tìm Class Name
        # Tận dụng tính chất short-circuit của 'or'
        if name in self.classes or name in self.builtin_classes:
            return ClassType(name)

        raise UndeclaredIdentifier(name)
    
    # Helper methods maintaining original logic
    def _get_expr_type(self, expr):
        if isinstance(expr, IntLiteral):
            return PrimitiveType('int')
        if isinstance(expr, FloatLiteral):
            return PrimitiveType('float')
        if isinstance(expr, BoolLiteral):
            return PrimitiveType('boolean')
        if isinstance(expr, StringLiteral):
            return PrimitiveType('string')
        if isinstance(expr, NilLiteral):
            return ClassType('nil')
        if isinstance(expr, Identifier):
            return self._lookup_identifier(expr)
        if isinstance(expr, BinaryOp):
            return self._get_binary_op_type(expr)
        if isinstance(expr, UnaryOp):
            return self._get_unary_op_type(expr)
        if isinstance(expr, ArrayLiteral):
            return self._get_array_literal_type(expr)
        if isinstance(expr, ObjectCreation):
            class_info = self.classes.get(expr.class_name)
            if not class_info:
                raise UndeclaredClass(expr.class_name)

            constructors = [m for m in class_info.methods if m.name == "Constructor"]
            if not constructors and len(expr.args) == 0:
                return ClassType(expr.class_name)

            matched = None
            for ctor in constructors:
                if len(ctor.ftype.param_types) != len(expr.args):
                    continue

                ok = True
                for arg, param_type in zip(expr.args, ctor.ftype.param_types):
                    arg_type = self._get_expr_type(arg)
                    if not self._check_type_compatibility(param_type, arg_type, exact_match=False):  # allow int->float
                        ok = False
                        break
                if ok:
                    matched = ctor
                    break

            if not matched:
                raise TypeMismatchInExpression(expr)

            return ClassType(expr.class_name)

        if isinstance(expr, ThisExpression):
            self.visit(expr, None) 
            return ClassType(self.current_class)
        
        if isinstance(expr, ParenthesizedExpression):
            return self._get_expr_type(expr.expr)

        # METHODS OR ATTRIBUTES VIA POSTFIX
        if isinstance(expr, PostfixExpression):
            if self.in_attribute_init:
                if not self._is_constant_expression(expr):
                    raise IllegalConstantExpression(expr)

            return self._get_postfix_type(expr)

        if isinstance(expr, MethodCall):
            return self._get_method_call_type(expr)

        return None


    def _get_array_literal_type(self, expr: ArrayLiteral) -> Optional[Type]:
        if not expr.value:
            return None
        first_type = self._get_expr_type(expr.value[0])
        for e in expr.value[1:]:
            t = self._get_expr_type(e)
            if type(first_type) != type(t) or str(first_type) != str(t):
                return None
        return ArrayType(first_type, len(expr.value))

    def _get_lhs_type(self, lhs):
        if isinstance(lhs, IdLHS):
            return self._lookup_identifier(lhs.name)

        if isinstance(lhs, Identifier):
            return self._lookup_identifier(lhs)

        if isinstance(lhs, PostfixLHS):
            return self._get_postfix_type(lhs)

        return None

    def _check_type_compatibility(self, expected, actual, exact_match=False) -> bool:
        if type(expected) == type(actual) and str(expected) == str(actual):
            return True

        if exact_match:
            return False

        # Widen int -> float (assignment / return)
        if isinstance(expected, PrimitiveType) and expected.type_name == 'float':
            if isinstance(actual, PrimitiveType) and actual.type_name == 'int':
                return True

        # ArrayType
        if isinstance(expected, ArrayType) and isinstance(actual, ArrayType):
            if expected.size != actual.size:
                return False
            return self._check_type_compatibility(expected.element_type, actual.element_type)

        
        # ClassType with inheritance
        if isinstance(expected, ClassType) and isinstance(actual, ClassType):
            if actual.class_name == 'nil':
                return True
            actual_class = actual.class_name
            while actual_class:
                if actual_class == expected.class_name:
                    return True
                ci = self.classes.get(actual_class)
                actual_class = ci.parent if ci else None
            return False

        return False

    def _check_constant_initialization(self, expr, expected_type, node, is_final):
        if is_final and not self._is_constant_expression(expr):
            raise IllegalConstantExpression(expr)
                
        expr_type = self._get_expr_type(expr)
        if not self._check_type_compatibility(expected_type, expr_type):
            raise TypeMismatchInConstant(node)

    def _is_constant_expression(self, expr):
        if isinstance(expr, (IntLiteral, FloatLiteral, BoolLiteral, StringLiteral, NilLiteral)):
            return True

        if isinstance(expr, Identifier):
            name = expr.name
            # Local final variable only
            for scope in reversed(self.local_final):
                if name in scope:
                    return True
            return False

        if isinstance(expr, UnaryOp):
            return self._is_constant_expression(expr.operand)

        if isinstance(expr, BinaryOp):
            return (self._is_constant_expression(expr.left) and
                    self._is_constant_expression(expr.right))

        if isinstance(expr, ParenthesizedExpression):
            return self._is_constant_expression(expr.expr)

        if isinstance(expr, ArrayLiteral):
            return all(self._is_constant_expression(v) for v in expr.value)

        if isinstance(expr, PostfixExpression):
            # only this.final_attr allowed
            if not isinstance(expr.primary, ThisExpression):
                return False
            if len(expr.postfix_ops) != 1:
                return False
            op = expr.postfix_ops[0]
            if not isinstance(op, MemberAccess):
                return False
            attr = self._lookup_attribute_in_class_chain(self.current_class, op.member_name)
            return attr is not None and attr.is_final

        return False

    def _check_assign_to_constant(self, lhs, stmt_node):
        if isinstance(lhs, IdLHS) or isinstance(lhs, Identifier):
            name = lhs.name if isinstance(lhs, IdLHS) else lhs.name
            for scope in reversed(self.local_final):
                if name in scope:
                    raise CannotAssignToConstant(stmt_node)
            if self.current_class:
                attr = self._lookup_attribute_in_class_chain(self.current_class, name)
                if attr and attr.is_final:
                    raise CannotAssignToConstant(stmt_node)
        elif isinstance(lhs, PostfixLHS):
            last_op = lhs.postfix_expr.postfix_ops[-1]
            if isinstance(last_op, MemberAccess):
                attr = self._lookup_attribute_in_class_chain(self.current_class, last_op.member_name)
                if attr and attr.is_final:
                    raise CannotAssignToConstant(stmt_node)

    def _check_entry_point(self):
        for class_info in self.classes.values():
            for method in class_info.methods:
                if (method.name == 'main' and isinstance(method.ftype.return_type, PrimitiveType) and
                    method.is_static and method.ftype.return_type.type_name == 'void' and
                    len(method.ftype.param_types) == 0):
                    self.entry_point_found = True
                    return
        if not self.entry_point_found:
            raise NoEntryPoint()

    def _get_current_method_info(self) -> Optional[MethodInfo]:
        if not self.current_class or not self.current_method:
            return None
        class_info = self.classes.get(self.current_class)
        if not class_info:
            return None
        for method in class_info.methods:
            if method.name == self.current_method:
                return method
        return None

    def _get_binary_op_type(self, expr: BinaryOp) -> Optional[Type]:
        left_type = self._get_expr_type(expr.left)
        right_type = self._get_expr_type(expr.right)

        if left_type is None or right_type is None:
            return None

        # Arithmetic operators
        if expr.operator in ['+', '-', '*', '/']:
            if isinstance(left_type, PrimitiveType) and isinstance(right_type, PrimitiveType):
                if left_type.type_name not in ['int','float'] or right_type.type_name not in ['int','float']:
                    raise TypeMismatchInExpression(expr)
                if expr.operator == '/':
                    return PrimitiveType('float')
                if left_type.type_name == 'float' or right_type.type_name == 'float':
                    return PrimitiveType('float')
                return PrimitiveType('int')
            else:
                raise TypeMismatchInExpression(expr)

        # integer only operators
        elif expr.operator in ['\\', '%']:
            if (isinstance(left_type, PrimitiveType) and left_type.type_name == 'int' and
                isinstance(right_type, PrimitiveType) and right_type.type_name == 'int'):
                return PrimitiveType('int')
            else:
                raise TypeMismatchInExpression(expr)

        # relational operators
        elif expr.operator in ['<', '>', '<=', '>=']:
            # Chỉ phép int / float
            if isinstance(left_type, PrimitiveType) and isinstance(right_type, PrimitiveType):
                if left_type.type_name not in ['int','float'] or right_type.type_name not in ['int','float']:
                    raise TypeMismatchInExpression(expr)
                return PrimitiveType('boolean')
            else:
                raise TypeMismatchInExpression(expr)

        elif expr.operator in ['==', '!=']:
            # Chỉ cho phép int, boolean, string
            if isinstance(left_type, PrimitiveType) and isinstance(right_type, PrimitiveType):
                if left_type.type_name != right_type.type_name:
                    raise TypeMismatchInExpression(expr)
                if left_type.type_name not in ['int','boolean','string']:
                    raise TypeMismatchInExpression(expr)
                return PrimitiveType('boolean')
            else:
                raise TypeMismatchInExpression(expr)

        # logical operators
        elif expr.operator in ['&&', '||']:
            if (isinstance(left_type, PrimitiveType) and left_type.type_name == 'boolean' and
                isinstance(right_type, PrimitiveType) and right_type.type_name == 'boolean'):
                return PrimitiveType('boolean')
            else:
                raise TypeMismatchInExpression(expr)

        # string concatenation
        elif expr.operator == '^':
            if (isinstance(left_type, PrimitiveType) and left_type.type_name == 'string' and
                isinstance(right_type, PrimitiveType) and right_type.type_name == 'string'):
                return PrimitiveType('string')
            else:
                raise TypeMismatchInExpression(expr)

        else:
            raise TypeMismatchInExpression(expr)

        return None

    def _get_unary_op_type(self, expr: UnaryOp) -> Type:
        operand_type = self._get_expr_type(expr.operand)
        
        if not operand_type:
            raise TypeMismatchInExpression(expr)
            
        if expr.operator in ['+', '-']:
            if isinstance(operand_type, PrimitiveType) and operand_type.type_name in ['int', 'float']:
                return operand_type
            else:
                raise TypeMismatchInExpression(expr)
                
        elif expr.operator == '!':
            if isinstance(operand_type, PrimitiveType) and operand_type.type_name == 'boolean':
                return PrimitiveType('boolean')
            else:
                raise TypeMismatchInExpression(expr)
        
        # fallback
        raise TypeMismatchInExpression(expr)

    def visit_member_access(self, ctx: MemberAccess, o=None):
        # obj phải là class type
        obj_type = self._get_expr_type(ctx.obj)
        if not isinstance(obj_type, ClassType):
            # nhưng nếu obj là ThisExpression, vẫn cho qua
            if isinstance(ctx.obj, ThisExpression):
                obj_type = ClassType(self.current_class)
            else:
                raise IllegalMemberAccess(ctx)

        class_info = self.classes.get(obj_type.class_name)
        if not class_info:
            raise UndeclaredClass(obj_type.class_name)

        # MemberAccess.name là string tạo từ ASTGeneration
        name = ctx.name

        # tìm attribute
        for attr in class_info.attributes:
            if attr.name == name:

                # ❗ static method accessing instance attribute:
                # CHO QUA nếu truy cập qua this
                if isinstance(ctx.obj, ThisExpression):
                    return attr.typ

                # ❗ Nếu truy cập qua ClassName.x → mới illegal
                method = self._get_current_method_info()
                if method and method.is_static and not attr.is_static:
                    raise IllegalMemberAccess(ctx)

                return attr.typ

        # attribute không tồn tại
        raise UndeclaredAttribute(name)

    def _is_class_name(self, name: str) -> bool:
        return name in self.classes or name in self.builtin_classes

    def _is_variable_in_scope(self, name: str) -> bool:
        # Kiểm tra xem name có phải là biến cục bộ hoặc tham số không
        for scope in reversed(self.local_env):
            if name in scope:
                return True
        return False

    def _lookup_method(self, class_name: str, method_name: str):
        # Tìm method leo theo cây kế thừa
        while class_name:
            if class_name not in self.classes:
                return None
            class_info = self.classes[class_name]
            for method in class_info.methods:
                if method.name == method_name:
                    return method
            class_name = class_info.parent
        return None

    def _get_postfix_type(self, node):
        if isinstance(node, PostfixLHS):
            postfix = node.postfix_expr
        elif isinstance(node, PostfixExpression):
            postfix = node
        else:
            return self._get_expr_type(node) # Fallback

        # 1. Xác định Base Type và Context (Static hay Instance?)
        base = postfix.primary
        current_type = self._get_expr_type(base)
        
        # Biến cờ xác định xem ta đang truy cập thông qua Tên Class (Static) hay Object (Instance)
        is_static_access = False
        
        if isinstance(base, Identifier):
            # Nếu tên identifier trùng với tên Class VÀ không phải là biến cục bộ/tham số
            # -> Đây là truy cập tĩnh (VD: Math.PI)
            if self._is_class_name(base.name) and not self._is_variable_in_scope(base.name):
                is_static_access = True
                # Nếu là class name, _get_expr_type trả về ClassType, ta giữ nguyên
        
        # 2. Duyệt qua chuỗi truy cập (.a, .b(), [i]...)
        for op in postfix.postfix_ops:
            
            # --- Trường hợp 1: Array Access [index] ---
            if isinstance(op, ArrayAccess):
                if not isinstance(current_type, ArrayType):
                    raise TypeMismatchInExpression(postfix)
                idx_type = self._get_expr_type(op.index)
                if not (isinstance(idx_type, PrimitiveType) and idx_type.type_name == 'int'):
                    # [FIX] Raise lỗi trên biểu thức index cụ thể thay vì cả postfix
                    raise TypeMismatchInExpression(op.index)
                
                current_type = current_type.element_type
                is_static_access = False
                continue

            # --- Trường hợp 2: Member Access .id ---
            elif isinstance(op, MemberAccess):
                if not isinstance(current_type, ClassType):
                    raise TypeMismatchInExpression(postfix)
                
                # Tìm attribute trong class chain
                attr = self._lookup_attribute_in_class_chain(current_type.class_name, op.member_name)
                if not attr:
                    raise UndeclaredAttribute(op.member_name)

                # KIỂM TRA QUY TẮC STATIC/INSTANCE
                if is_static_access:
                    # Gọi qua Class (VD: Point.x) -> Attribute phải là static
                    if not attr.is_static:
                        raise IllegalMemberAccess(op)
                else:
                    # Gọi qua Object (VD: p.x) -> Attribute KHÔNG được là static
                    if attr.is_static:
                         raise IllegalMemberAccess(op)

                current_type = attr.typ
                is_static_access = False # Kết quả lấy attribute là giá trị, không phải Class
                continue

            # --- Trường hợp 3: Method Call .method() ---
            elif isinstance(op, MethodCall):
                if not isinstance(current_type, ClassType):
                    raise TypeMismatchInExpression(postfix)
                
                # Tìm method
                method = self._lookup_method(current_type.class_name, op.method_name)
                if not method:
                    raise UndeclaredMethod(op.method_name)

                # KIỂM TRA QUY TẮC STATIC/INSTANCE
                if is_static_access:
                     # Gọi qua Class (VD: Math.sin()) -> Method phải là static
                    if not method.is_static:
                        raise IllegalMemberAccess(op)
                else:
                    # Gọi qua Object (VD: m.add()) -> Method KHÔNG được là static
                    if method.is_static:
                        raise IllegalMemberAccess(op)

                # Kiểm tra tham số
                if len(op.args) != len(method.ftype.param_types):
                    raise TypeMismatchInExpression(postfix)

                for arg, expected in zip(op.args, method.ftype.param_types):
                    arg_type = self._get_expr_type(arg)
                    # Cho phép coercion (VD: int -> float)
                    if not self._check_type_compatibility(expected, arg_type):
                        raise TypeMismatchInExpression(postfix)

                current_type = method.ftype.return_type
                is_static_access = False # Kết quả hàm trả về là giá trị
                continue

        return current_type

    def _get_method_call_type(self, call: MethodCall):
        obj_type = self._get_expr_type(call.obj)
        accessed_via_this = isinstance(call.obj, ThisExpression)

        if not isinstance(obj_type, ClassType):
            if isinstance(call.obj, ThisExpression):
                obj_type = ClassType(self.current_class)
            else:
                raise IllegalMemberAccess(call)

        class_info = self.classes.get(obj_type.class_name)
        if not class_info:
            raise UndeclaredClass(obj_type.class_name)

        name = call.method.name
        found = None

        ci = class_info
        while ci and not found:
            for m in ci.methods:
                if m.name == name:
                    found = m
                    break
            ci = self.classes.get(ci.parent) if ci.parent else None

        if not found:
            raise UndeclaredMethod(name)

        cur_method = self._get_current_method_info()

        # FIX: Static methods cannot be called through 'this' reference
        if found.is_static and accessed_via_this:
            raise IllegalMemberAccess(f".{name}()")
            
        # FIX: Instance methods in static context are allowed if accessed via 'this'
        if cur_method and cur_method.is_static and not found.is_static and not accessed_via_this:
            raise IllegalMemberAccess(f".{name}()")

        if len(call.args) != len(found.ftype.param_types):
            raise TypeMismatchInExpression(call)

        for arg, e in zip(call.args, found.ftype.param_types):
            t = self._get_expr_type(arg)
            if not self._check_type_compatibility(e, t):
                raise TypeMismatchInExpression(call)

        return found.ftype.return_type

    # Required visitor methods with minimal implementation
    def visit_parameter(self, ctx: Parameter, o: Any = None):
        pass

    def visit_primitive_type(self, ctx: PrimitiveType, o: Any = None):
        pass

    def visit_array_type(self, ctx: ArrayType, o: Any = None):
        pass

    def visit_class_type(self, ctx: ClassType, o: Any = None):
        pass

    def visit_reference_type(self, ctx: ReferenceType, o: Any = None):
        pass

    def visit_attribute(self, ctx: Attribute, o: Any = None):
        if ctx.init_value:
            self.visit(ctx.init_value, o)

    def visit_variable(self, ctx: Variable, o: Any = None):
        pass

    def visit_id_lhs(self, ctx: IdLHS, o: Any = None):
        pass

    def visit_postfix_lhs(self, ctx: PostfixLHS, o: Any = None):
        pass

    def visit_binary_op(self, ctx: BinaryOp, o: Any = None):
        self.visit(ctx.left, o)
        self.visit(ctx.right, o)

    def visit_unary_op(self, ctx: UnaryOp, o: Any = None):
        self.visit(ctx.operand, o)

    def visit_postfix_expression(self, ctx: PostfixExpression, o: Any = None):
        self.visit(ctx.primary, o)
        for op in ctx.postfix_ops:
            self.visit(op, o)

    def visit_method_call(self, ctx: MethodCall, o: Any = None):
        for arg in ctx.args:
            self.visit(arg, o)

    def visit_array_access(self, ctx: ArrayAccess, o: Any = None):
        self.visit(ctx.index, o)

    def visit_object_creation(self, ctx: ObjectCreation, o: Any = None):
        for arg in ctx.args:
            self.visit(arg, o)

    def visit_identifier(self, ctx: Identifier, o: Any = None):
        pass

    def visit_this_expression(self, ctx: ThisExpression, o: Any = None):
        # Kiểm tra xem có đang ở trong phương thức static không
        if self.current_method:
            method_info = self._get_current_method_info()
            if method_info and method_info.is_static:
                # Dùng this trong static context là IllegalMemberAccess
                raise IllegalMemberAccess(ctx)

    def visit_parenthesized_expression(self, ctx: ParenthesizedExpression, o: Any = None):
        self.visit(ctx.expr, o)

    def visit_int_literal(self, ctx: IntLiteral, o: Any = None):
        pass

    def visit_float_literal(self, ctx: FloatLiteral, o: Any = None):
        pass

    def visit_bool_literal(self, ctx: BoolLiteral, o: Any = None):
        pass

    def visit_string_literal(self, ctx: StringLiteral, o: Any = None):
        pass

    def visit_nil_literal(self, ctx: NilLiteral, o: Any = None):
        pass

    def visit_method_invocation_statement(self, ctx: MethodInvocationStatement, o: Any = None):
        method_call = ctx.method_call
        try:
            if isinstance(method_call, MethodCall):
                ret_type = self._get_method_call_type(method_call)
            elif isinstance(method_call, PostfixExpression):
                ret_type = self._get_postfix_type(method_call)
            else:
                ret_type = self.visit(method_call, o)
        except TypeMismatchInExpression:
            # Convert to statement-level error
            raise TypeMismatchInStatement(ctx)

        # statement-level: ensure void return type
        if isinstance(ret_type, PrimitiveType) and ret_type.type_name != "void":
            raise TypeMismatchInStatement(ctx)

    def visit_method_invocation(self, ctx, o: Any = None):
        pass

    def visit_static_member_access(self, ctx, o: Any = None):
        pass

    def visit_static_method_invocation(self, ctx, o: Any = None):
        pass