"""
AST Generation module for OPLang programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""

from functools import reduce
from build.OPLangVisitor import OPLangVisitor
from build.OPLangParser import OPLangParser
from src.utils.nodes import *


class ASTGeneration(OPLangVisitor):
    # program: classdecl EOF;
    def visitProgram(self, ctx:OPLangParser.ProgramContext):
        return Program(self.visit(ctx.classdecl()))
    
    # classdecl: classdecl CLASS ID exte LB memberlist RB | CLASS ID exte LB memberlist RB; 
    def visitClassdecl(self, ctx:OPLangParser.ClassdeclContext): 
        class_name = ctx.ID().getText() 
        super_class = self.visit(ctx.exte()) 
        members = self.visit(ctx.memberlist()) 
        if ctx.classdecl(): 
            return self.visit(ctx.classdecl()) + [ClassDecl(class_name, super_class, members)] 
        else: 
            return [ClassDecl(class_name, super_class, members)]
        
    # exte: EXTENDS ID | ; 
    def visitExte(self, ctx:OPLangParser.ExteContext):
        return ctx.ID().getText() if ctx.EXTENDS() else None

    # memberlist: memberlist attributeDecl | memberlist methodDecl | memberlist consDecl | memberlist desDecl | ; 
    def visitMemberlist(self, ctx:OPLangParser.MemberlistContext):
        if ctx.getChildCount() == 0:
            return []
        else:
            return self.visit(ctx.memberlist()) + [self.visit(ctx.getChild(1))]

    # ============================================================================
                        # Attribute declaration
    # ============================================================================
    # attributeDecl: optModifiers typenotvoid attrilist SM;
    def visitAttributeDecl(self, ctx:OPLangParser.AttributeDeclContext):
        temp = self.visit(ctx.optModifiers())
        is_static = temp[1]
        is_final = temp[0]
        atrr_type = self.visit(ctx.typenotvoid())
        attributes = self.visit(ctx.attrilist())
        return AttributeDecl(is_static, is_final, atrr_type, attributes)
    
    # optModifiers: FINAL | STATIC | FINAL STATIC | STATIC FINAL | ;
    def visitOptModifiers(self, ctx:OPLangParser.OptModifiersContext):
        if ctx.getChildCount() == 1: 
            if ctx.FINAL():
                return [True, False]    # Final có, static không
            else:
                return [False, True]    # Final không, static có
        elif ctx.getChildCount() == 2:
            return [True, True]         # Final có, static có
        else:
            return [False, False]       # Final không, static không
            
    # attrilist: attriname moreAttri;
    def visitAttrilist(self, ctx:OPLangParser.AttrilistContext):
        return [self.visit(ctx.attriname())] + self.visit(ctx.moreAttri())

    # moreAttri: CM attriname moreAttri | ;
    def visitMoreAttri(self, ctx:OPLangParser.MoreAttriContext):
        return [] if ctx.getChildCount()==0 else [self.visit(ctx.attriname())] + self.visit(ctx.moreAttri())  
      
    # attriname: ID optAssign;
    def visitAttriname(self, ctx:OPLangParser.AttrinameContext):
        name = ctx.ID().getText()
        init_expr = self.visit(ctx.optAssign())
        return Attribute(name, init_expr)
    
    # optAssign: ASSIGN expr | ;
    def visitOptAssign(self, ctx:OPLangParser.OptAssignContext):
        return self.visit(ctx.expr()) if ctx.ASSIGN() else None
    #============================================================================
                        # Method declaration
    # ============================================================================
    # methodDecl: STATIC? type ID LP paramList? RP blockstmt;
    def visitMethodDecl(self, ctx:OPLangParser.MethodDeclContext):
        is_static = ctx.STATIC() is not None
        return_type = self.visit(ctx.type_())
        name = ctx.ID().getText()
        params = self.visit(ctx.paramList()) if ctx.paramList() else []
        body = self.visit(ctx.blockstmt())
        return MethodDecl(is_static, return_type, name, params, body)
    
    # paramList: paramList SM param | param;
    def visitParamList(self, ctx:OPLangParser.ParamListContext):
        return self.visit(ctx.param()) if ctx.getChildCount()==1 else self.visit(ctx.paramList()) + self.visit(ctx.param())
    
    # param: metype paramIds;
    def visitParam(self, ctx:OPLangParser.ParamContext):
        param_type = self.visit(ctx.metype())
        param_names = self.visit(ctx.paramIds())
        return [Parameter(param_type, name) for name in param_names]
    
    # paramIds: paramIds CM ID | ID;
    def visitParamIds(self, ctx:OPLangParser.ParamIdsContext):
        if ctx.CM():
            return self.visit(ctx.paramIds()) + [ctx.ID().getText()]
        else:
            return [ctx.ID().getText()]

    # metype: INT | FLOAT | BOOLEAN | STRING | arraytype | ID | alltype1 AMPERSTAND;
    def visitMetype (self, ctx:OPLangParser.MetypeContext): 
        if ctx.arraytype():
            return self.visit(ctx.arraytype())
        elif ctx.ID():  
            return ClassType(ctx.ID().getText())
        elif ctx.AMPERSTAND():  
            return ReferenceType(self.visit(ctx.alltype1()))
        else:
            return PrimitiveType(ctx.getChild(0).getText())
        
    # alltype1: INT | FLOAT | BOOLEAN | STRING | arraytype | ID; 
    def visitAlltype1(self, ctx:OPLangParser.Alltype1Context):
        if ctx.arraytype():
            return self.visit(ctx.arraytype())
        elif ctx.ID():  
            return ClassType(ctx.ID().getText())
        else:
            return PrimitiveType(ctx.getChild(0).getText())
    # ============================================================================
                        # Constructor declaration
    # ============================================================================
    # consDecl: defaultcons | copycons | userdefinedcons;
    def visitConsDecl(self, ctx:OPLangParser.ConsDeclContext):
        if ctx.defaultcons():
            return self.visit(ctx.defaultcons())
        elif ctx.copycons():
            return self.visit(ctx.copycons())
        elif ctx.userdefinedcons():
            return self.visit(ctx.userdefinedcons()) 
        
    # defaultcons: ID LP RP blockstmt;
    def visitDefaultcons(self, ctx:OPLangParser.DefaultconsContext):
        return ConstructorDecl(ctx.ID().getText(), [], self.visit(ctx.blockstmt()))
    
    # copycons: ID LP ID ID RP blockstmt;
    def visitCopycons(self, ctx:OPLangParser.CopyconsContext):
        return ConstructorDecl(ctx.ID(0).getText(), [Parameter(ClassType(ctx.ID(1).getText()), ctx.ID(2).getText())], self.visit(ctx.blockstmt()))
    
    # userdefinedcons: ID LP paralist RP blockstmt;
    def visitUserdefinedcons(self, ctx:OPLangParser.UserdefinedconsContext):
        return ConstructorDecl(ctx.ID().getText(), self.visit(ctx.paralist()), self.visit(ctx.blockstmt()))

    # paralist: paralistsmall | ;
    def visitParalist(self, ctx:OPLangParser.ParalistContext):
        return [] if ctx.getChildCount() == 0 else self.visit(ctx.paralistsmall())
    
    # paralistsmall: paralistsmall SM para | para;
    def visitParalistsmall(self, ctx:OPLangParser.ParalistsmallContext):
        return self.visit(ctx.para()) if ctx.getChildCount()==1 else self.visit(ctx.paralistsmall()) + self.visit(ctx.para())
    
    # para: type idlist;
    def visitPara(self, ctx:OPLangParser.ParaContext):
        return [Parameter(self.visit(ctx.type_()), name) for name in self.visit(ctx.idlist())]
    
    # idlist: idlist CM ID | ID; 
    def visitIdlist(self, ctx:OPLangParser.IdlistContext):
        if ctx.CM():
            return self.visit(ctx.idlist()) + [ctx.ID().getText()]
        else:
            return [ctx.ID().getText()]

    # ============================================================================
                         # Destructor declaration
    # ============================================================================
    # desDecl: TILDE ID LP RP blockstmt;
    def visitDesDecl(self, ctx:OPLangParser.DesDeclContext):
        return DestructorDecl(ctx.ID().getText(), self.visit(ctx.blockstmt()))
    
    # ============================================================================
                        # Type
    # ============================================================================
    # type: INT | FLOAT | BOOLEAN | STRING | VOID | arraytype | ID | alltype AMPERSTAND;
    def visitType(self, ctx:OPLangParser.TypeContext):
        if ctx.arraytype():
            return self.visit(ctx.arraytype())
        elif ctx.ID():
            return ClassType(ctx.ID().getText())
        elif ctx.alltype():
            return ReferenceType(self.visit(ctx.alltype()))
        else:
            return PrimitiveType(ctx.getChild(0).getText())
        
    # typenotvoid: INT | FLOAT | BOOLEAN | STRING | arraytype | ID | alltype AMPERSTAND
    def visitTypenotvoid(self, ctx:OPLangParser.TypenotvoidContext):
        if ctx.arraytype():
            return self.visit(ctx.arraytype())
        elif ctx.ID():
            return ClassType(ctx.ID().getText())
        elif ctx.alltype():
            return ReferenceType(self.visit(ctx.alltype()))
        else:
            return PrimitiveType(ctx.getChild(0).getText())
    

    # alltype: INT | FLOAT | BOOLEAN | STRING | arraytype | ID;  
    def visitAlltype(self, ctx:OPLangParser.AlltypeContext):
        if ctx.arraytype():
            return self.visit(ctx.arraytype())
        elif ctx.ID():
            return ClassType(ctx.ID().getText())
        else:
            return PrimitiveType(ctx.getChild(0).getText())
    # arraytype: (INT | FLOAT | BOOLEAN | STRING | ID) LSB INTLIT RSB ; 
    def visitArraytype(self, ctx:OPLangParser.ArraytypeContext):
        size = int(ctx.INTLIT().getText())
        if ctx.ID():
            return ArrayType(ClassType(ctx.ID().getText()), size)
        else:
            return ArrayType(PrimitiveType(ctx.getChild(0).getText()), size)
    # ==================================================== =========================
                        # Expression 
    # ============================================================================
    # expr:  expr1 LE expr1 | expr1 GE expr1 | expr1 LT expr1  | expr1 GT expr1 | expr1 ;
    def visitExpr(self, ctx:OPLangParser.ExprContext):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expr1(0))
        else:
            return BinaryOp(self.visit(ctx.expr1(0)), ctx.getChild(1).getText(), self.visit(ctx.expr1(1)))
        
    # expr1:  expr2 NEQ expr2 | expr2 EQ expr2 | expr2 ;
    def visitExpr1(self, ctx:OPLangParser.Expr1Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expr2(0))
        elif ctx.NEQ():
            left = self.visit(ctx.expr2(0))
            right = self.visit(ctx.expr2(1))
            return BinaryOp(left, ctx.NEQ().getText(), right)
        else:
            left = self.visit(ctx.expr2(0))
            right = self.visit(ctx.expr2(1))
            return BinaryOp(left, ctx.EQ().getText(), right)
        
    # expr2: expr2 OR expr3 | expr2 AND expr3 | expr3 ;
    def visitExpr2(self, ctx:OPLangParser.Expr2Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expr3())
        elif ctx.OR():
            left = self.visit(ctx.expr2())
            right = self.visit(ctx.expr3())
            return BinaryOp(left, ctx.OR().getText(), right)
        else:
            left = self.visit(ctx.expr2())
            right = self.visit(ctx.expr3())
            return BinaryOp(left, ctx.AND().getText(), right)
        
    # expr3: expr3 ADD expr4 | expr3 SUB expr4 | expr4 ;
    def visitExpr3(self, ctx:OPLangParser.Expr3Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expr4())
        else:
            left = self.visit(ctx.expr3())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.expr4())
            return BinaryOp(left, op, right)
    # expr4: expr4 MUL expr5 | expr4 MOD expr5 | expr4 INTDIV expr5 | expr4 FLOATDIV expr5 | expr5;
    def visitExpr4(self, ctx:OPLangParser.Expr4Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expr5())
        else:
            left = self.visit(ctx.expr4())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.expr5())
            return BinaryOp(left, op, right)
        
    # expr5: expr5 CONCAT expr6 | expr6;
    def visitExpr5(self, ctx:OPLangParser.Expr5Context):
        return self.visit(ctx.expr6()) if ctx.getChildCount()==1 else BinaryOp(self.visit(ctx.expr5()), ctx.CONCAT().getText(), self.visit(ctx.expr6()))
    
    # expr6: NOT expr6 | expr7;
    def visitExpr6(self, ctx:OPLangParser.Expr6Context):
        return self.visit(ctx.expr7()) if ctx.getChildCount()==1 else UnaryOp(ctx.NOT().getText(), self.visit(ctx.expr6()))

    # expr7: ADD expr7 | SUB expr7 | expr8 ;
    def visitExpr7(self, ctx:OPLangParser.Expr7Context):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.expr8())
        elif ctx.ADD():
            return UnaryOp(ctx.ADD().getText(), self.visit(ctx.expr7()))
        else:
            return UnaryOp(ctx.SUB().getText(), self.visit(ctx.expr7()))
        
    # expr8: expr10 memberaccess? arrayaccess? ;
    # expr8: expr10 | expr10 memberaccess | expr10 arrayaccess | expr10 memberaccess arrayaccess ;
    def visitExpr8(self, ctx:OPLangParser.Expr8Context):
        if not (ctx.memberaccess()) and not(ctx.arrayaccess()):
            return self.visit(ctx.expr10())
        else:
            primary = self.visit(ctx.expr10())
            postfix_ops1 = self.visit(ctx.memberaccess()) if ctx.memberaccess() else []
            postfix_ops2 = self.visit(ctx.arrayaccess()) if ctx.arrayaccess() else []
            return PostfixExpression(primary, postfix_ops1 + postfix_ops2)
     
    # memberaccess: memberaccess DOT ID | memberaccess DOT ID LP exprlist RP | DOT ID | DOT ID LP exprlist RP;
    def visitMemberaccess(self, ctx:OPLangParser.MemberaccessContext):
        if ctx.memberaccess():
            if ctx.LP():
                method_name = ctx.ID().getText() 
                args = self.visit(ctx.exprlist())
                return self.visit(ctx.memberaccess()) + [MethodCall(method_name, args)]
            else:
                member_name = ctx.ID().getText()
                return self.visit(ctx.memberaccess()) + [MemberAccess(member_name)]
        else:
            if ctx.LP():
                method_name = ctx.ID().getText() 
                args = self.visit(ctx.exprlist())
                return [MethodCall(method_name, args)]
            else:
                member_name = ctx.ID().getText()
                return [MemberAccess(member_name)]
    
    # arrayaccess: arrayaccess LSB expr RSB | LSB expr RSB ;
    def visitArrayaccess(self, ctx:OPLangParser.ArrayaccessContext):
        if ctx.arrayaccess():
            index = self.visit(ctx.expr())
            return self.visit(ctx.arrayaccess()) + [ArrayAccess(index)] 
        else:
            return [ArrayAccess(self.visit(ctx.expr()))]
    

    # expr10: oc | expr11 ;
    def visitExpr10(self, ctx:OPLangParser.Expr10Context):
        if ctx.oc():
            return self.visit(ctx.oc())
        else:
            return self.visit(ctx.expr11())
        
    # expr11: INTLIT | TRUE | FALSE | FLOATLIT | key | STRINGLIT | ID | LP expr RP | arraylit;
    def visitExpr11(self, ctx:OPLangParser.Expr11Context):
        if ctx.INTLIT():
            return IntLiteral(int(ctx.INTLIT().getText()))  
        elif ctx.FLOATLIT():
            return FloatLiteral(float(ctx.FLOATLIT().getText()))
        elif ctx.STRINGLIT():
            return StringLiteral(ctx.STRINGLIT().getText())
        elif ctx.TRUE():
            return BoolLiteral(True)
        elif ctx.FALSE():
            return BoolLiteral(False)
        elif ctx.key():
            return self.visit(ctx.key())
        elif ctx.ID():
            return Identifier(ctx.ID().getText())
        elif ctx.LP():
            return ParenthesizedExpression(self.visit(ctx.expr()))
        else:   
            return self.visit(ctx.arraylit())
        
    # key: TRUE | FALSE | NIL | THIS;
    def visitKey(self, ctx:OPLangParser.KeyContext):
        if ctx.TRUE():
            return BoolLiteral(True)
        elif ctx.FALSE():
            return BoolLiteral(False)
        elif ctx.NIL():
            return NilLiteral()
        else:
            return ThisExpression()
        
    # oc: NEW ID LP exprlist RP ;
    def visitOc(self, ctx:OPLangParser.OcContext):
        class_name = ctx.ID().getText()
        args = self.visit(ctx.exprlist())
        return ObjectCreation(class_name, args)
    
    # exprlist: exprlistsmall | ;
    def visitExprlist(self, ctx:OPLangParser.ExprlistContext):
        return [] if ctx.getChildCount() == 0 else self.visit(ctx.exprlistsmall())
    
    # exprlistsmall: exprlistsmall CM expr | expr ;
    def visitExprlistsmall(self, ctx:OPLangParser.ExprlistsmallContext):
        return [self.visit(ctx.expr())] if ctx.getChildCount()==1 else self.visit(ctx.exprlistsmall()) + [self.visit(ctx.expr())]
  
    # ============================================================================
                        # Array Literal
    # ============================================================================
    # primary: ID | arraylit | literal | THIS | NEW ID LP exprlist RP | LP expr RP;
    def visitPrimary(self, ctx:OPLangParser.PrimaryContext):
        if ctx.ID():
            return Identifier(ctx.ID().getText())
        elif ctx.arraylit():
            return self.visit(ctx.arraylit())
        elif ctx.literal():
            return self.visit(ctx.literal())
        elif ctx.THIS():
            return ThisExpression()
        elif ctx.NEW():
            class_name = ctx.ID().getText()
            args = self.visit(ctx.exprlist())
            return ObjectCreation(class_name, args)
        else:   # LP expr RP
            return ParenthesizedExpression(self.visit(ctx.expr()))
    # literal: INTLIT | FLOATLIT | TRUE | FALSE | STRINGLIT | arraylit | NIL;
    def visitLiteral(self, ctx:OPLangParser.LiteralContext):
        if ctx.INTLIT():
            return IntLiteral(int(ctx.INTLIT().getText()))  
        elif ctx.FLOATLIT():
            return FloatLiteral(float(ctx.FLOATLIT().getText()))
        elif ctx.STRINGLIT():
            return StringLiteral(ctx.STRINGLIT().getText())
        elif ctx.TRUE():
            return BoolLiteral(True)
        elif ctx.FALSE():
            return BoolLiteral(False)
        elif ctx.NIL():
            return NilLiteral()
        else:   # arraylit
            return self.visit(ctx.arraylit())
        
    # arraylit:  LB alist RB;
    def visitArraylit(self, ctx:OPLangParser.ArraylitContext):
        return ArrayLiteral(self.visit(ctx.alist()))
    
    # alist: alist CM arrayElement | arrayElement ;
    def visitAlist(self, ctx:OPLangParser.AlistContext):
        if ctx.alist():
            return self.visit(ctx.alist()) + [self.visit(ctx.arrayElement())]
        else:
            return [self.visit(ctx.arrayElement())]
        
    # arrayElement: INTLIT | NIL | FLOATLIT | TRUE | FALSE | STRINGLIT;
    def visitArrayElement(self, ctx:OPLangParser.ArrayElementContext):
        if ctx.INTLIT():
            return IntLiteral(int(ctx.INTLIT().getText()))  
        elif ctx.FLOATLIT():
            return FloatLiteral(float(ctx.FLOATLIT().getText()))
        elif ctx.STRINGLIT():
            return StringLiteral(ctx.STRINGLIT().getText())
        elif ctx.TRUE():
            return BoolLiteral(True)
        elif ctx.FALSE():
            return BoolLiteral(False)
        else:   # NIL
            return NilLiteral()
    
    # ============================================================================
                        # Statement
    # ============================================================================
    #  stmt: blockstmt | assignstmt | ifstmt | forstmt | breakstmt | continuestmt | returnstmt | methodinvostmt;
    def visitStmt(self, ctx:OPLangParser.StmtContext):  
        if ctx.blockstmt():
            return self.visit(ctx.blockstmt())
        elif ctx.assignstmt():
            return self.visit(ctx.assignstmt())
        elif ctx.ifstmt():
            return self.visit(ctx.ifstmt())
        elif ctx.forstmt():
            return self.visit(ctx.forstmt())
        elif ctx.breakstmt():
            return self.visit(ctx.breakstmt())
        elif ctx.continuestmt():
            return self.visit(ctx.continuestmt())
        elif ctx.returnstmt():
            return self.visit(ctx.returnstmt())
        elif ctx.methodinvostmt():
            return self.visit(ctx.methodinvostmt())
        
    # blockstmt: LB listblockstmt RB ;
    def visitBlockstmt(self, ctx:OPLangParser.BlockstmtContext):
        return self.visit(ctx.listblockstmt())
    
    # listblockstmt: sevardecl stmtlist |  ;
    def visitListblockstmt(self, ctx:OPLangParser.ListblockstmtContext):    
        if ctx.sevardecl(): 
            return BlockStatement(self.visit(ctx.sevardecl()), self.visit(ctx.stmtlist()))
        else:
            return BlockStatement([], [])
        
    # sevardecl: sevardecl FINAL typenotvoid attrilist SM | sevardecl typenotvoid attrilist SM | ;
    def visitSevardecl(self, ctx:OPLangParser.SevardeclContext):
        if ctx.getChildCount() == 0: 
            return []
        var_type = self.visit(ctx.typenotvoid())
        attrs = [Variable(attr.name, attr.init_value) for attr in self.visit(ctx.attrilist())]
        if ctx.FINAL():
            decls = [VariableDecl(True, var_type, attrs)]
            return self.visit(ctx.sevardecl()) + decls
        else:
            return self.visit(ctx.sevardecl()) + [VariableDecl(False, var_type, attrs)]
         

    # stmtlist: stmtlist stmt | ;
    def visitStmtlist(self, ctx):
        if ctx.stmtlist():
            return self.visit(ctx.stmtlist()) + [self.visit(ctx.stmt())]   
        else:
            return []  
    
    # /* Assignment statement */
    # assignstmt: lhs ASSIGN expr SM ;
    def visitAssignstmt(self, ctx:OPLangParser.AssignstmtContext):
        lhs = self.visit(ctx.lhs())
        rhs = self.visit(ctx.expr())
        return AssignmentStatement(lhs, rhs)   
    
    # lhs: (temp4 | THIS) memberaccess? arrayaccess |  (temp4 | THIS) memberaccess? DOT ID | ID;
    def visitLhs(self, ctx:OPLangParser.LhsContext):
        if ctx.getChildCount() == 1:  # ID
            return IdLHS(ctx.ID().getText())
        prefix = self.visit(ctx.temp4()) if ctx.temp4() else ThisExpression()
        postfix_ops = []
        if ctx.DOT():
            if ctx.memberaccess():
                postfix_ops = self.visit(ctx.memberaccess())
                
            postfix_ops += [MemberAccess(ctx.ID().getText())]
            return PostfixLHS(PostfixExpression(prefix, postfix_ops))
        else:
            if ctx.memberaccess():
                postfix_ops += self.visit(ctx.memberaccess())
            if ctx.arrayaccess():
                postfix_ops += self.visit(ctx.arrayaccess())
            return PostfixLHS(PostfixExpression(prefix, postfix_ops))
                   
    # temp4: INTLIT | FLOATLIT | TRUE | FALSE | STRINGLIT | ID | LP expr RP | NIL | arraylit;
    def visitTemp4(self, ctx:OPLangParser.Temp4Context):
        if ctx.INTLIT():
            return IntLiteral(int(ctx.INTLIT().getText()))  
        elif ctx.FLOATLIT():
            return FloatLiteral(float(ctx.FLOATLIT().getText()))
        elif ctx.STRINGLIT():
            return StringLiteral(ctx.STRINGLIT().getText())
        elif ctx.TRUE():
            return BoolLiteral(True)
        elif ctx.FALSE():
            return BoolLiteral(False)
        elif ctx.ID():
            return Identifier(ctx.ID().getText())
        elif ctx.LP():
            return ParenthesizedExpression(self.visit(ctx.expr()))
        elif ctx.NIL():
            return NilLiteral()
        else:   # arraylit
            return self.visit(ctx.arraylit())
   

    # /* If statement */
    # ifstmt: IF expr THEN stmt (ELSE stmt)?;
    def visitIfstmt(self, ctx:OPLangParser.IfstmtContext):
        condition = self.visit(ctx.expr())
        then_stmt = self.visit(ctx.stmt(0))
        else_stmt = self.visit(ctx.stmt(1)) if ctx.ELSE() else None
        return IfStatement(condition, then_stmt, else_stmt)
    
    # /* For statement */
    # forstmt: FOR ID ASSIGN expr TO expr DO stmt | FOR ID ASSIGN expr DOWNTO expr DO stmt;
    def visitForstmt(self, ctx:OPLangParser.ForstmtContext):
        variable = ctx.ID().getText()
        start_expr = self.visit(ctx.expr(0))
        end_expr = self.visit(ctx.expr(1))
        direction = ctx.TO().getText() if ctx.TO() else ctx.DOWNTO().getText()
        body = self.visit(ctx.stmt())
        return ForStatement(variable, start_expr, direction, end_expr, body)

    # breakstmt: BREAK SM;
    def visitBreakstmt(self, ctx):
        return BreakStatement()

    # continuestmt: CONTINUE SM;
    def visitContinuestmt(self, ctx):
        return ContinueStatement()

    # returnstmt: RETURN expr SM | RETURN SM ;
    def visitReturnstmt(self, ctx):
        return ReturnStatement(self.visit(ctx.expr())) if ctx.expr() else ReturnStatement(None)

    # /* Method Invocation statement */
    # methodinvostmt: expr10 memberaccess? DOT ID LP exprlist RP SM ;
    def visitMethodinvostmt(self, ctx:OPLangParser.MethodinvostmtContext):
        prefix = self.visit(ctx.expr10())
        postfix_ops = self.visit(ctx.memberaccess()) if ctx.memberaccess() else []
        postfix_ops += [MethodCall(ctx.ID().getText(), self.visit(ctx.exprlist()))]
        return MethodInvocationStatement(PostfixExpression(prefix, postfix_ops))
        
