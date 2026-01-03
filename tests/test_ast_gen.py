from tests.utils import ASTGenerator


def test_001():
    """Test basic class declaration AST generation"""
    source = """class TestClass {
        int x;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(PrimitiveType(int), [Attribute(x)])])])"
    # Just check that it doesn't return an error
    assert str(ASTGenerator(source).generate()) == expected


def test_002():
    """Test class with method declaration AST generation"""
    source = """class TestClass {
        void main() {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_003():
    """Test class with constructor AST generation"""
    source = """class TestClass {
        int x;
        TestClass(int x) {
            this.x := x;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(PrimitiveType(int), [Attribute(x)]), ConstructorDecl(TestClass([Parameter(PrimitiveType(int) x)]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).x)) := Identifier(x))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_004():
    """Test class with inheritance AST generation"""
    source = """class Child extends Parent {
        int y;
    }"""
    expected = "Program([ClassDecl(Child, extends Parent, [AttributeDecl(PrimitiveType(int), [Attribute(y)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_005():
    """Test static and final attributes AST generation"""
    source = """class TestClass {
        static final int MAX_SIZE := 100;
        final float PI := 3.14;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(static final PrimitiveType(int), [Attribute(MAX_SIZE = IntLiteral(100))]), AttributeDecl(final PrimitiveType(float), [Attribute(PI = FloatLiteral(3.14))])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_006():
    """Test if-else statement AST generation"""
    source = """class TestClass {
        void main() {
            if x > 0 then {
                return x;
            } else {
                return 0;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[IfStatement(if BinaryOp(Identifier(x), >, IntLiteral(0)) then BlockStatement(stmts=[ReturnStatement(return Identifier(x))]), else BlockStatement(stmts=[ReturnStatement(return IntLiteral(0))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_007():
    """Test for loop AST generation"""
    source = """class TestClass {
        void main() {
            int sum := 0;
            for i := 1 to 10 do {
                sum := sum + i;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(sum = IntLiteral(0))])], stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(10) do BlockStatement(stmts=[AssignmentStatement(IdLHS(sum) := BinaryOp(Identifier(sum), +, Identifier(i)))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_008():
    """Test array operations AST generation"""
    source = """class TestClass {
        void main() {
            int[5] arr;
            arr[0] := 42;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ArrayType(PrimitiveType(int)[5]), [Variable(arr)])], stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(arr)[IntLiteral(0)])) := IntLiteral(42))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_009():
    """Test object creation and method call AST generation"""
    source = """class TestClass {
        void main() {
            Rectangle r := new Rectangle(5.0, 3.0);
            float area := r.getArea();
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ClassType(Rectangle), [Variable(r = ObjectCreation(new Rectangle(FloatLiteral(5.0), FloatLiteral(3.0))))]), VariableDecl(PrimitiveType(float), [Variable(area = PostfixExpression(Identifier(r).getArea()))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_010():
    """Test reference type AST generation"""
    source = """class TestClass {
        void swap(int & a; int & b) {
            int temp := a;
            a := b;
            b := temp;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) swap([Parameter(ReferenceType(PrimitiveType(int) &) a), Parameter(ReferenceType(PrimitiveType(int) &) b)]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(temp = Identifier(a))])], stmts=[AssignmentStatement(IdLHS(a) := Identifier(b)), AssignmentStatement(IdLHS(b) := Identifier(temp))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_011():
    """Test destructor AST generation"""
    source = """class TestClass {
        ~TestClass() {
            int x := 0;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [DestructorDecl(~TestClass(), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(0))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_012():
    """Test multiple class declarations"""
    source = """class A {
        int x;
    }
    class B {
        float y;
    }"""
    expected = "Program([ClassDecl(A, [AttributeDecl(PrimitiveType(int), [Attribute(x)])]), ClassDecl(B, [AttributeDecl(PrimitiveType(float), [Attribute(y)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_013():
    """Test multiple attributes in one declaration"""
    source = """class TestClass {
        int x, y, z;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(PrimitiveType(int), [Attribute(x), Attribute(y), Attribute(z)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_014():
    """Test attributes with initialization"""
    source = """class TestClass {
        int x := 10, y := 20;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(PrimitiveType(int), [Attribute(x = IntLiteral(10)), Attribute(y = IntLiteral(20))])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_015():
    """Test string attribute"""
    source = """class TestClass {
        string name := "John";
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(PrimitiveType(string), [Attribute(name = StringLiteral(\'John\'))])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_016():
    """Test boolean attribute"""
    source = """class TestClass {
        boolean flag := true;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(PrimitiveType(boolean), [Attribute(flag = BoolLiteral(True))])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_017():
    """Test static method"""
    source = """class TestClass {
        static int add(int a; int b) {
            return a + b;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(static PrimitiveType(int) add([Parameter(PrimitiveType(int) a), Parameter(PrimitiveType(int) b)]), BlockStatement(stmts=[ReturnStatement(return BinaryOp(Identifier(a), +, Identifier(b)))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_018():
    """Test method with multiple parameters of same type"""
    source = """class TestClass {
        int sum(int a, b, c) {
            return a + b + c;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(int) sum([Parameter(PrimitiveType(int) a), Parameter(PrimitiveType(int) b), Parameter(PrimitiveType(int) c)]), BlockStatement(stmts=[ReturnStatement(return BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), +, Identifier(c)))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_019():
    """Test method with no parameters"""
    source = """class TestClass {
        int getValue() {
            return 42;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(int) getValue([]), BlockStatement(stmts=[ReturnStatement(return IntLiteral(42))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_020():
    """Test method with array parameter"""
    source = """class TestClass {
        void process(int[10] arr) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) process([Parameter(ArrayType(PrimitiveType(int)[10]) arr)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_021():
    """Test method with class type parameter"""
    source = """class TestClass {
        void process(Student s) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) process([Parameter(ClassType(Student) s)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_022():
    """Test copy constructor"""
    source = """class TestClass {
        TestClass(TestClass other) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [ConstructorDecl(TestClass([Parameter(ClassType(TestClass) other)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_023():
    """Test default constructor"""
    source = """class TestClass {
        TestClass() {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [ConstructorDecl(TestClass([]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_024():
    """Test constructor with multiple parameters"""
    source = """class TestClass {
        TestClass(int x; float y; string name) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [ConstructorDecl(TestClass([Parameter(PrimitiveType(int) x), Parameter(PrimitiveType(float) y), Parameter(PrimitiveType(string) name)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_025():
    """Test array type attribute"""
    source = """class TestClass {
        int[5] numbers;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(ArrayType(PrimitiveType(int)[5]), [Attribute(numbers)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_026():
    """Test class type attribute"""
    source = """class TestClass {
        Student student;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(ClassType(Student), [Attribute(student)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_027():
    """Test binary operator addition"""
    source = """class TestClass {
        void main() {
            int result := 5 + 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = BinaryOp(IntLiteral(5), +, IntLiteral(3)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_028():
    """Test binary operator subtraction"""
    source = """class TestClass {
        void main() {
            int result := 10 - 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = BinaryOp(IntLiteral(10), -, IntLiteral(3)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_029():
    """Test binary operator multiplication"""
    source = """class TestClass {
        void main() {
            int result := 5 * 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = BinaryOp(IntLiteral(5), *, IntLiteral(3)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_030():
    """Test binary operator division"""
    source = """class TestClass {
        void main() {
            float result := 10.0 / 3.0;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(float), [Variable(result = BinaryOp(FloatLiteral(10.0), /, FloatLiteral(3.0)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_031():
    """Test binary operator modulo"""
    source = """class TestClass {
        void main() {
            int result := 10 % 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = BinaryOp(IntLiteral(10), %, IntLiteral(3)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_032():
    """Test binary operator integer division"""
    source = """class TestClass {
        void main() {
            int result := 10 \\ 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = BinaryOp(IntLiteral(10), \\, IntLiteral(3)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_033():
    """Test comparison operator equal"""
    source = """class TestClass {
        void main() {
            boolean result := 5 == 5;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(IntLiteral(5), ==, IntLiteral(5)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_034():
    """Test comparison operator not equal"""
    source = """class TestClass {
        void main() {
            boolean result := 5 != 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(IntLiteral(5), !=, IntLiteral(3)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_035():
    """Test comparison operator less than"""
    source = """class TestClass {
        void main() {
            boolean result := 3 < 5;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(IntLiteral(3), <, IntLiteral(5)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_036():
    """Test comparison operator greater than"""
    source = """class TestClass {
        void main() {
            boolean result := 5 > 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(IntLiteral(5), >, IntLiteral(3)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_037():
    """Test comparison operator less than or equal"""
    source = """class TestClass {
        void main() {
            boolean result := 3 <= 5;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(IntLiteral(3), <=, IntLiteral(5)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_038():
    """Test comparison operator greater than or equal"""
    source = """class TestClass {
        void main() {
            boolean result := 5 >= 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(IntLiteral(5), >=, IntLiteral(3)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_039():
    """Test logical operator AND"""
    source = """class TestClass {
        void main() {
            boolean result := true && false;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(BoolLiteral(True), &&, BoolLiteral(False)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_040():
    """Test logical operator OR"""
    source = """class TestClass {
        void main() {
            boolean result := true || false;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(BoolLiteral(True), ||, BoolLiteral(False)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_041():
    """Test unary operator NOT"""
    source = """class TestClass {
        void main() {
            boolean result := !true;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = UnaryOp(!, BoolLiteral(True)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_042():
    """Test unary operator positive"""
    source = """class TestClass {
        void main() {
            int result := +5;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = UnaryOp(+, IntLiteral(5)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_043():
    """Test unary operator negative"""
    source = """class TestClass {
        void main() {
            int result := -5;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = UnaryOp(-, IntLiteral(5)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_044():
    """Test string concatenation"""
    source = """class TestClass {
        void main() {
            string result := "Hello" ^ " World";
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(string), [Variable(result = BinaryOp(StringLiteral(\'Hello\'), ^, StringLiteral(\' World\')))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_045():
    """Test parenthesized expression"""
    source = """class TestClass {
        void main() {
            int result := (5 + 3) * 2;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = BinaryOp(ParenthesizedExpression((BinaryOp(IntLiteral(5), +, IntLiteral(3)))), *, IntLiteral(2)))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_046():
    """Test member access"""
    source = """class TestClass {
        void main() {
            int value := obj.x;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(obj).x))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_047():
    """Test chained member access"""
    source = """class TestClass {
        void main() {
            int value := obj.field1.field2;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(obj).field1.field2))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_048():
    """Test method call without arguments"""
    source = """class TestClass {
        void main() {
            int value := obj.getValue();
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(obj).getValue()))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_049():
    """Test method call with arguments"""
    source = """class TestClass {
        void main() {
            int value := obj.calculate(5, 3);
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(obj).calculate(IntLiteral(5), IntLiteral(3))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_050():
    """Test array access"""
    source = """class TestClass {
        void main() {
            int value := arr[0];
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(arr)[IntLiteral(0)]))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_051():
    """Test multi-dimensional array access"""
    source = """class TestClass {
        void main() {
            int value := arr[0][1];
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(arr)[IntLiteral(0)][IntLiteral(1)]))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_052():
    """Test member access then array access"""
    source = """class TestClass {
        void main() {
            int value := obj.arr[0];
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(obj).arr[IntLiteral(0)]))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_053():
    """Test this expression"""
    source = """class TestClass {
        void main() {
            int value := this.x;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(ThisExpression(this).x))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_054():
    """Test nil literal"""
    source = """class TestClass {
        void main() {
            Student s := nil;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ClassType(Student), [Variable(s = NilLiteral(nil))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_055():
    """Test array literal with integers"""
    source = """class TestClass {
        void main() {
            int[3] arr := {1, 2, 3};
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ArrayType(PrimitiveType(int)[3]), [Variable(arr = ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3)}))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_056():
    """Test array literal with floats"""
    source = """class TestClass {
        void main() {
            float[3] arr := {1.1, 2.2, 3.3};
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ArrayType(PrimitiveType(float)[3]), [Variable(arr = ArrayLiteral({FloatLiteral(1.1), FloatLiteral(2.2), FloatLiteral(3.3)}))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_057():
    """Test array literal with strings"""
    source = """class TestClass {
        void main() {
            string[2] arr := {"hello", "world"};
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ArrayType(PrimitiveType(string)[2]), [Variable(arr = ArrayLiteral({StringLiteral(\'hello\'), StringLiteral(\'world\')}))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_058():
    """Test array literal with booleans"""
    source = """class TestClass {
        void main() {
            boolean[2] arr := {true, false};
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ArrayType(PrimitiveType(boolean)[2]), [Variable(arr = ArrayLiteral({BoolLiteral(True), BoolLiteral(False)}))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_059():
    """Test array literal with nil"""
    source = """class TestClass {
        void main() {
            int[3] arr := {1, nil, 3};
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ArrayType(PrimitiveType(int)[3]), [Variable(arr = ArrayLiteral({IntLiteral(1), NilLiteral(nil), IntLiteral(3)}))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_060():
    """Test simple assignment to variable"""
    source = """class TestClass {
        void main() {
            int x;
            x := 10;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x)])], stmts=[AssignmentStatement(IdLHS(x) := IntLiteral(10))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_061():
    """Test assignment to member field"""
    source = """class TestClass {
        void main() {
            obj.x := 10;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(obj).x)) := IntLiteral(10))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_062():
    """Test assignment to array element"""
    source = """class TestClass {
        void main() {
            arr[0] := 10;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(arr)[IntLiteral(0)])) := IntLiteral(10))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_063():
    """Test assignment to this member"""
    source = """class TestClass {
        void main() {
            this.x := 10;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(ThisExpression(this).x)) := IntLiteral(10))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_064():
    """Test if statement without else"""
    source = """class TestClass {
        void main() {
            if x > 0 then {
                x := x + 1;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[IfStatement(if BinaryOp(Identifier(x), >, IntLiteral(0)) then BlockStatement(stmts=[AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(x), +, IntLiteral(1)))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_065():
    """Test nested if statements"""
    source = """class TestClass {
        void main() {
            if x > 0 then {
                if y > 0 then {
                    return x + y;
                }
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[IfStatement(if BinaryOp(Identifier(x), >, IntLiteral(0)) then BlockStatement(stmts=[IfStatement(if BinaryOp(Identifier(y), >, IntLiteral(0)) then BlockStatement(stmts=[ReturnStatement(return BinaryOp(Identifier(x), +, Identifier(y)))]))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected
    

def test_066():
    """Test for loop with downto"""
    source = """class TestClass {
        void main() {
            for i := 10 downto 1 do {
                x := x + i;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[ForStatement(for i := IntLiteral(10) downto IntLiteral(1) do BlockStatement(stmts=[AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(x), +, Identifier(i)))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_067():
    """Test nested for loops"""
    source = """class TestClass {
        void main() {
            for i := 1 to 10 do {
                for j := 1 to 10 do {
                    x := i + j;
                }
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(10) do BlockStatement(stmts=[ForStatement(for j := IntLiteral(1) to IntLiteral(10) do BlockStatement(stmts=[AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(i), +, Identifier(j)))]))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_068():
    """Test break statement"""
    source = """class TestClass {
        void main() {
            for i := 1 to 10 do {
                break;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(10) do BlockStatement(stmts=[BreakStatement()]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_069():
    """Test continue statement"""
    source = """class TestClass {
        void main() {
            for i := 1 to 10 do {
                continue;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(10) do BlockStatement(stmts=[ContinueStatement()]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_070():
    """Test return statement with expression"""
    source = """class TestClass {
        int getValue() {
            return 42;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(int) getValue([]), BlockStatement(stmts=[ReturnStatement(return IntLiteral(42))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_071():
    """Test return statement without expression"""
    source = """class TestClass {
        void doSomething() {
            return;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) doSomething([]), BlockStatement(stmts=[ReturnStatement(return None)]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_072():
    """Test method invocation statement"""
    source = """class TestClass {
        void main() {
            obj.method();
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(obj).method()))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_073():
    """Test method invocation with arguments"""
    source = """class TestClass {
        void main() {
            obj.calculate(5, 10);
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(obj).calculate(IntLiteral(5), IntLiteral(10))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_074():
    """Test chained method invocation"""
    source = """class TestClass {
        void main() {
            obj.getChild().method();
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(Identifier(obj).getChild().method()))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_075():
    """Test block statement with multiple variables"""
    source = """class TestClass {
        void main() {
            int x, y;
            float z;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x), Variable(y)]), VariableDecl(PrimitiveType(float), [Variable(z)])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_076():
    """Test final variable declaration"""
    source = """class TestClass {
        void main() {
            final int x := 10;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(final PrimitiveType(int), [Variable(x = IntLiteral(10))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_077():
    """Test empty block statement"""
    source = """class TestClass {
        void main() {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_078():
    """Test complex expression with precedence"""
    source = """class TestClass {
        void main() {
            int result := 5 + 3 * 2;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = BinaryOp(IntLiteral(5), +, BinaryOp(IntLiteral(3), *, IntLiteral(2))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_079():
    """Test class with multiple members"""
    source = """class TestClass {
        int x;
        void method1() {}
        TestClass() {}
        ~TestClass() {}
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(PrimitiveType(int), [Attribute(x)]), MethodDecl(PrimitiveType(void) method1([]), BlockStatement(stmts=[])), ConstructorDecl(TestClass([]), BlockStatement(stmts=[])), DestructorDecl(~TestClass(), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_080():
    """Test static attribute"""
    source = """class TestClass {
        static int count;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(static PrimitiveType(int), [Attribute(count)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_081():
    """Test final attribute"""
    source = """class TestClass {
        final int MAX := 100;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(final PrimitiveType(int), [Attribute(MAX = IntLiteral(100))])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_082():
    """Test static final attribute"""
    source = """class TestClass {
        static final int VERSION := 1;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(static final PrimitiveType(int), [Attribute(VERSION = IntLiteral(1))])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_083():
    """Test float array type"""
    source = """class TestClass {
        float[10] data;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(ArrayType(PrimitiveType(float)[10]), [Attribute(data)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_084():
    """Test boolean array type"""
    source = """class TestClass {
        boolean[5] flags;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(ArrayType(PrimitiveType(boolean)[5]), [Attribute(flags)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_085():
    """Test string array type"""
    source = """class TestClass {
        string[3] names;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(ArrayType(PrimitiveType(string)[3]), [Attribute(names)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_086():
    """Test class array type"""
    source = """class TestClass {
        Student[20] students;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(ArrayType(ClassType(Student)[20]), [Attribute(students)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_087():
    """Test reference type parameter"""
    source = """class TestClass {
        void modify(int & x) {
            x := x + 1;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) modify([Parameter(ReferenceType(PrimitiveType(int) &) x)]), BlockStatement(stmts=[AssignmentStatement(IdLHS(x) := BinaryOp(Identifier(x), +, IntLiteral(1)))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_088():
    """Test reference type with class"""
    source = """class TestClass {
        void process(Student & s) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) process([Parameter(ReferenceType(ClassType(Student) &) s)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_089():
    """Test reference type with array"""
    source = """class TestClass {
        void process(int[10] & arr) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) process([Parameter(ReferenceType(ArrayType(PrimitiveType(int)[10]) &) arr)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_090():
    """Test method with mixed parameter types"""
    source = """class TestClass {
        void process(int x; float & y; string z) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) process([Parameter(PrimitiveType(int) x), Parameter(ReferenceType(PrimitiveType(float) &) y), Parameter(PrimitiveType(string) z)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_091():
    """Test array return type"""
    source = """class TestClass {
        int[5] getData() {
            return {1, 2, 3, 4, 5};
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(ArrayType(PrimitiveType(int)[5]) getData([]), BlockStatement(stmts=[ReturnStatement(return ArrayLiteral({IntLiteral(1), IntLiteral(2), IntLiteral(3), IntLiteral(4), IntLiteral(5)}))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_092():
    """Test class type return type"""
    source = """class TestClass {
        Student getStudent() {
            return nil;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(ClassType(Student) getStudent([]), BlockStatement(stmts=[ReturnStatement(return NilLiteral(nil))]))])])"
    assert str(ASTGenerator(source).generate()) == expected

# def test_093():
#     """Test complex postfix expression"""
#     source = """class TestClass {
#         void main() {
#             int value := obj.getArray()[0].getValue();
#         }
#     }"""
#     expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(obj).getArray()[IntLiteral(0)].getValue()))])], stmts=[]))])])"
#     assert str(ASTGenerator(source).generate()) == expected


# def test_094():
#     """Test assignment with complex LHS"""
#     source = """class TestClass {
#         void main() {
#             obj.arr[0].value := 10;
#         }
#     }"""
#     expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(obj).arr[IntLiteral(0)].value)) := IntLiteral(10))]))])])"
#     assert str(ASTGenerator(source).generate()) == expected


def test_095():
    """Test multiple expressions in for loop"""
    source = """class TestClass {
        void main() {
            for i := x + 1 to y - 1 do {
                x := i;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[ForStatement(for i := BinaryOp(Identifier(x), +, IntLiteral(1)) to BinaryOp(Identifier(y), -, IntLiteral(1)) do BlockStatement(stmts=[AssignmentStatement(IdLHS(x) := Identifier(i))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_096():
    """Test complex boolean expression"""
    source = """class TestClass {
        void main() {
            boolean result := (x > 0) && (y < 10) || (z == 5);
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(BinaryOp(ParenthesizedExpression((BinaryOp(Identifier(x), >, IntLiteral(0)))), &&, ParenthesizedExpression((BinaryOp(Identifier(y), <, IntLiteral(10))))), ||, ParenthesizedExpression((BinaryOp(Identifier(z), ==, IntLiteral(5))))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_097():
    """Test nested object creation"""
    source = """class TestClass {
        void main() {
            Container c := new Container(new Item(5));
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ClassType(Container), [Variable(c = ObjectCreation(new Container(ObjectCreation(new Item(IntLiteral(5))))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_098():
    """Test method with multiple semicolon-separated parameters"""
    source = """class TestClass {
        void process(int a, b; float c, d; boolean flag) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) process([Parameter(PrimitiveType(int) a), Parameter(PrimitiveType(int) b), Parameter(PrimitiveType(float) c), Parameter(PrimitiveType(float) d), Parameter(PrimitiveType(boolean) flag)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_099():
    """Test constructor with multiple semicolon-separated parameters"""
    source = """class TestClass {
        TestClass(int x, y; float z) {
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [ConstructorDecl(TestClass([Parameter(PrimitiveType(int) x), Parameter(PrimitiveType(int) y), Parameter(PrimitiveType(float) z)]), BlockStatement(stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_100():
    """Test if-else with complex conditions"""
    source = """class TestClass {
        void main() {
            if (x > 0) && (x < 10) then {
                return x;
            } else {
                return 0;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[IfStatement(if BinaryOp(ParenthesizedExpression((BinaryOp(Identifier(x), >, IntLiteral(0)))), &&, ParenthesizedExpression((BinaryOp(Identifier(x), <, IntLiteral(10))))) then BlockStatement(stmts=[ReturnStatement(return Identifier(x))]), else BlockStatement(stmts=[ReturnStatement(return IntLiteral(0))]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_101():
    """Test multiple variable declarations with initialization"""
    source = """class TestClass {
        void main() {
            int x := 1, y := 2, z := 3;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(1)), Variable(y = IntLiteral(2)), Variable(z = IntLiteral(3))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_102():
    """Test method invocation as expression in assignment"""
    source = """class TestClass {
        void main() {
            int result := obj.calculate(x, y);
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = PostfixExpression(Identifier(obj).calculate(Identifier(x), Identifier(y))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_103():
    """Test three-level inheritance"""
    source = """class GrandParent {
        int x;
    }
    class Parent extends GrandParent {
        int y;
    }
    class Child extends Parent {
        int z;
    }"""
    expected = "Program([ClassDecl(GrandParent, [AttributeDecl(PrimitiveType(int), [Attribute(x)])]), ClassDecl(Parent, extends GrandParent, [AttributeDecl(PrimitiveType(int), [Attribute(y)])]), ClassDecl(Child, extends Parent, [AttributeDecl(PrimitiveType(int), [Attribute(z)])])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_104():
    """Test unary minus with complex expression"""
    source = """class TestClass {
        void main() {
            int result := -(x + y);
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = UnaryOp(-, ParenthesizedExpression((BinaryOp(Identifier(x), +, Identifier(y))))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_105():
    """Test unary plus with complex expression"""
    source = """class TestClass {
        void main() {
            int result := +(x * y);
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(result = UnaryOp(+, ParenthesizedExpression((BinaryOp(Identifier(x), *, Identifier(y))))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_106():
    """Test NOT with complex boolean expression"""
    source = """class TestClass {
        void main() {
            boolean result := !((x > 0) && (y < 10));
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = UnaryOp(!, ParenthesizedExpression((BinaryOp(ParenthesizedExpression((BinaryOp(Identifier(x), >, IntLiteral(0)))), &&, ParenthesizedExpression((BinaryOp(Identifier(y), <, IntLiteral(10)))))))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_107():
    """Test string concatenation chain"""
    source = """class TestClass {
        void main() {
            string result := "Apple" ^ " " ^ "Pen";
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(string), [Variable(result = BinaryOp(BinaryOp(StringLiteral(\'Apple\'), ^, StringLiteral(\' \')), ^, StringLiteral(\'Pen\')))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_108():
    """Test for loop with break and continue"""
    source = """class TestClass {
        void main() {
            for i := 1 to 100 do {
                if i % 2 == 0 then continue;
                if i > 50 then break;
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[ForStatement(for i := IntLiteral(1) to IntLiteral(100) do BlockStatement(stmts=[IfStatement(if BinaryOp(BinaryOp(Identifier(i), %, IntLiteral(2)), ==, IntLiteral(0)) then ContinueStatement()), IfStatement(if BinaryOp(Identifier(i), >, IntLiteral(50)) then BreakStatement())]))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_109():
    """Test nested blocks"""
    source = """class TestClass {
        void main() {
            {
                int x := 10;
                {
                    int y := 20;
                }
            }
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(x = IntLiteral(10))])], stmts=[BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(y = IntLiteral(20))])], stmts=[])])]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_110():
    """Test assignment with object creation"""
    source = """class TestClass {
        void main() {
            Student s;
            s := new Student("John", 20);
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(ClassType(Student), [Variable(s)])], stmts=[AssignmentStatement(IdLHS(s) := ObjectCreation(new Student(StringLiteral('John'), IntLiteral(20))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_111():
    """Test mixed arithmetic and comparison operators"""
    source = """class TestClass {
        void main() {
            boolean result := x + y > z * 2;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(boolean), [Variable(result = BinaryOp(BinaryOp(Identifier(x), +, Identifier(y)), >, BinaryOp(Identifier(z), *, IntLiteral(2))))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_112():
    """Test method call on this"""
    source = """class TestClass {
        void main() {
            this.helper(5);
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[MethodInvocationStatement(PostfixExpression(ThisExpression(this).helper(IntLiteral(5))))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_113():
    """Test assignment to nested array element"""
    source = """class TestClass {
        void main() {
            matrix[i][j] := value;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(stmts=[AssignmentStatement(PostfixLHS(PostfixExpression(Identifier(matrix)[Identifier(i)][Identifier(j)])) := Identifier(value))]))])])"
    assert str(ASTGenerator(source).generate()) == expected


def test_114():
    """Test complex member access chain"""
    source = """class TestClass {
        void main() {
            int value := a.b.c.d.e;
        }
    }"""
    expected = "Program([ClassDecl(TestClass, [MethodDecl(PrimitiveType(void) main([]), BlockStatement(vars=[VariableDecl(PrimitiveType(int), [Variable(value = PostfixExpression(Identifier(a).b.c.d.e))])], stmts=[]))])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_115():
    """Test all primitive types in one class"""
    source = """class TestClass {
        int intVal;
        float floatVal;
        boolean boolVal;
        string stringVal;
    }"""
    expected = "Program([ClassDecl(TestClass, [AttributeDecl(PrimitiveType(int), [Attribute(intVal)]), AttributeDecl(PrimitiveType(float), [Attribute(floatVal)]), AttributeDecl(PrimitiveType(boolean), [Attribute(boolVal)]), AttributeDecl(PrimitiveType(string), [Attribute(stringVal)])])])"
    assert str(ASTGenerator(source).generate()) == expected


