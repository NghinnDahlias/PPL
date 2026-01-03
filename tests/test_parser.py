from utils import Parser


def test_001():
    """Test basic class with main method"""
    source = """class Program { static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_002():
    """Test method with parameters"""
    source = """class Math { int add(int a; int b) { return a + b; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_003():
    """Test class with attribute declaration"""
    source = """class Test { int x; static void main() { x := 42; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_004():
    """Test class with string attribute"""
    source = """class Test { string name; static void main() { name := "Alice"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_005():
    """Test final attribute declaration"""
    source = """class Constants { final float PI := 3.14159; static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_006():
    """Test if-else statement"""
    source = """class Test { 
        static void main() { 
            if (x > 0) then { 
                io.writeStrLn("positive"); 
            } else { 
                io.writeStrLn("negative"); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_007():
    """Test for loop with to keyword"""
    source = """class Test { 
        static void main() { 
            int i;
            for i := 1 to 10 do { 
                i := i + 1; 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_008():
    """Test for loop with downto keyword"""
    source = """class Test { 
        static void main() { 
            int i;
            for i := 10 downto 1 do { 
                io.writeInt(i); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_009():
    """Test array declaration and access"""
    source = """class Test { 
        static void main() { 
            int[3] arr := {1, 2, 3};
            int first;
            first := arr[0];
            arr[1] := 42;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_010():
    """Test string concatenation and object creation"""
    source = """class Test { 
        static void main() { 
            string result;
            result := "Hello" ^ " " ^ "World";
            Test obj;
            obj := new Test();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_011():
    """Test parser error: missing closing brace in class declaration"""
    source = """class Test { int x := 1; """  # Thiếu dấu }
    expected = "Error on line 1 col 25: <EOF>"
    assert Parser(source).parse() == expected

def test_012():
    """Test default constructor"""
    source = """class Test { Test() { x := 1; } int x; }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_013():
    """Test copy constructor"""
    source = """class Test { Test(Test other) { this.x := other.x; } int x; }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_014():
    """Test nested blocks inside main"""
    source = """class Test {
        static void main() {
            { { { x := 1; } y := 2; } z := 3; }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_015():
    """Test function with multiple parameters inside class"""
    source = """class Math {
        int add(int a; float b; bool c; string d) {
            return 0;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
def test_016():
    """Test class inheritance"""
    source = """class Animal { int age; } class Dog extends Animal { string breed; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_017():
    """Test empty class"""
    source = """class Empty { }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_018():
    """Test multiple attribute declarations in one line"""
    source = """class Test { int x, y, z; static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_019():
    """Test static final attribute in any order"""
    source = """class Test { final static int COUNT := 10; static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_020():
    """Test multiple classes"""
    source = """class A { int x; } class B { float y; } class C extends A { boolean flag; }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_021():
    """Test user-defined constructor with parameters"""
    source = """class Rectangle { Rectangle(float w; float h) { width := w; height := h; } float width, height; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_022():
    """Test destructor"""
    source = """class Test { ~Test() { io.writeStr("destroyed"); } int x; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_023():
    """Test class with all constructor types"""
    source = """class Point { 
        Point() { x := 0; y := 0; }
        Point(Point other) { x := other.x; y := other.y; }
        Point(int px; int py) { x := px; y := py; }
        ~Point() { io.writeStr("Point destroyed"); }
        int x, y;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_024():
    """Test constructor with static attribute access"""
    source = """class Counter { Counter() { Counter.count := Counter.count + 1; } static int count; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_025():
    """Test constructor with array initialization"""
    source = """class ArrayHolder { ArrayHolder() { arr[0] := 1; arr[1] := 2; } int[5] arr; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_026():
    """Test constructor with method calls"""
    source = """class Test { Test() { this.init(); } void init() { x := 42; } int x; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_027():
    """Test multiple constructors"""
    source = """class Multi { 
        Multi() {}
        Multi(int a) { x := a; }
        Multi(int a; int b) { x := a; y := b; }
        int x, y;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_028():
    """Test constructor with complex expressions"""
    source = """class Complex { Complex(int real; int imag) { this.real := real * 2 + 1; this.imag := imag - 3; } int real, imag; }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_029():
    """Test reference parameter"""
    source = """class Test { void modify(int & x) { x := 10; } static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_030():
    """Test reference return type"""
    source = """class Test { int & getRef() { return this.x; } int x; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_031():
    """Test reference variable declaration"""
    source = """class Test { static void main() { int x; int & ref := x; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_032():
    """Test method chaining with references"""
    source = """class Builder { Builder & append(string text) { return this; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_033():
    """Test array reference parameter"""
    source = """class Test { void process(int[5] & arr) { arr[0] := 42; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_034():
    """Test multiple reference parameters"""
    source = """class Swapper { void swap(int & a; int & b) { int temp := a; a := b; b := temp; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_035():
    """Test reference to object"""
    source = """class Test { static void main() { Test obj := new Test(); Test & ref := obj; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_036():
    """Test reference assignment in method"""
    source = """class Test { void test() { int x := 5; int & r := x; r := 10; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_037():
    """Test reference with array access"""
    source = """class Test { int & getElement(int[10] & arr; int index) { return arr[index]; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_038():
    """Test complex reference usage"""
    source = """class Matrix { 
        int & at(int row; int col) { return data[row * width + col]; }
        int[100] data; 
        int width;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_039():
    source = """class Test {
        static void main() {
            if (x > 0) then {
                if (x < 10) then {
                    io.writeStr("single digit");
                }
            } else {
                io.writeStr("negative or zero");
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_040():
    """Test nested for loops"""
    source = """class Test {
        static void main() {
            int i, j;
            for i := 1 to 5 do {
                for j := 1 to 3 do {
                    io.writeInt(i * j);
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_041():
    """Test break statement"""
    source = """class Test {
        static void main() {
            int i;
            for i := 1 to 100 do {
                if (i == 50) then break;
                io.writeInt(i);
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_042():
    """Test continue statement"""
    source = """class Test {
        static void main() {
            int i;
            for i := 1 to 10 do {
                if (i % 2 == 0) then continue;
                io.writeInt(i);
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_043():
    """Test if without else"""
    source = """class Test {
        static void main() {
            if (flag == true) then {
                io.writeStr("flag is true");
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_044():
    """Test complex boolean expressions in if"""
    source = """class Test {
        static void main() {
            if ((x > 0) && (y < 10) || (z == 5)) then {
                io.writeStr("complex condition met");
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_045():
    source = """class Test {
        static void main() {
            int i;
            for i := (x + y) to (z * 2 - 1) do {
                arr[i] := i * i;
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_046():
    source = """class Test {
        static void main() {
            int[9] matrix;
            matrix[0] := 1;
            matrix[4] := 5;
            matrix[8] := 9;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_047():
    source = """class Test {
        float[5] floats := {1.0, 2.5, 3.14, 4.0, 5.99};
        boolean[3] flags := {true, false, true};
        string[2] names := {"Alice", "Bob"};
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
  
def test_048():
    source = """class Test {
        static void main() {
            int[10] arr;
            arr[i + j] := arr[k * 2] + arr[l - 1];
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_049():
    source = """class Test {
        int getIndex() { return 5; }
        static void main() {
            Test t := new Test();
            int[10] arr;
            arr[t.getIndex()] := 42;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_050():
    """Test empty array literal"""
    source = """class Test {
        int[0] empty := {};
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_051():
    source = """class Test {
        int[1000] bigArray;
        static void main() {
            int[1000] localArr;
            localArr[999] := 1000;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_052():
    source = """class Test {
        static void main() {
            string greeting := "Bạn, " ^ "Yêu, " ^ "PPL," ^ " KHÔNGGGGGGGGGG!";
            io.writeStrLn(greeting);
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_053():
    source = """class MathUtils {
        static int add(int a; int b) { return a + b; }
        int multiply(int a; int b) { return a * b; }
        static void main() {
            int sum := MathUtils.add(5, 3);
            MathUtils utils := new MathUtils();
            int product := utils.multiply(4, 6);
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_054():
    source = """class Test {
        static void main() {
            int[3] indices := {0, 1, 2};
            int[5] data := {10, 20, 30, 40, 50};
            int result := data[indices[1]];
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_055():
    source = """class Test {
        static void main() {
            int result := 2 + 3 * 4 - 5 / 2;
            float fresult := 2.5 + 3.0 * 4.2 - 5.1 / 2.0;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_056():    
    source = """class Test {
            static void main() {
                boolean result := (x > 5) && (y < 10) || !(z == 0);
            }
        }"""
    expected = "success"
    assert Parser(source).parse() == expected
        
def test_057():
    source = """class Test {
        static void main() {
            int positive := +5;
            int negative := -10;
            boolean notTrue := !true;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_058():
    source = """class Test {
        static void main() {
            float result := 5 + 3.14;
            int intPart := 10;
            float mixed := intPart * 2.5;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_059():
    source = """class Test {
        static void main() {
            Test obj := new Test();
            int value := obj.method().field[index];
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_060():
    source = """class Test {
        int value;
        void setValue(int value) {
            this.value := value + this.getValue();
        }
        int getValue() {
            return this.value;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_061():
    source = """class Point {
        static void main() {
            Point p1 := new Point();
            Point p2 := new Point(5, 10);
            Point p3 := new Point(p1);
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_062():
    """Empty class declaration"""
    source = """class Empty { }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_063():
    source = """class Point { int x; static int counter; }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_064():
    source = """class Config { final string VERSION := "1.0"; }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_065():
    source = """class Broken { int x }"""
    expected = "Error on line 1 col 21: }"""
    assert Parser(source).parse() == expected

def test_066():
    """Constructor without parameters"""
    source = """class Test { Test() { } }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_067():
    """Method with reference parameter"""
    source = """class Swap { void swap(int & a; int & b) { a := b; } }"""
    expected = "success"
    assert Parser(source).parse() == expected
        
def test_069():
    source = """class Math { static int square(int n) { return n * n; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_070():
    source = """class Bad { square(int n) { return n * n; } }"""
    expected = "success"""
    assert Parser(source).parse() == expected
    
def test_071():
    source = """class Test { static void main() { if (x == 0) then { x := 1; } else { x := 2; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_072():
    source = """class Test { static void main() { if (flag) then { return; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_073():
    source = """class Loop { static void main() { int i; for i := 1 to 5 do { io.writeInt(i); } } }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_074():
    source = """class Test { static void main() { int a := -5; int b := +10; boolean c := !false; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_075():
    source = """class Test { static void main() { int x := 1 + 2 * 3 - 4 / 2; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_076():
    source = """class Test { static void main() { boolean b := (a < b) && (c >= d) || (x == y); } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_077():
    source = """class Test { static void main() { float f := 12.34e+1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_078():
    source = """class Test { static void main() { int[3] arr := {1, 2, 3}; } }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_079():
    source = """class Test { static void main() { int[2] arr := {1, 2}; int x := arr[1]; } }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_080():  
    source = """class Test { int[0] arr := {}; }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_081():
    source = """class Test { int[] arr; }"""
    expected = "Error on line 1 col 17: ]"""
    assert Parser(source).parse() == expected

def test_082():
    source = """class Test { static void main() { Test t := new Test(); } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_083():
    source = """class Test { int x; static void main() { Test t := new Test(); int a := t.x; } }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_084():
    source = """class Calc { int add(int a; int b) { return a + b; } static void main() { Calc c := new Calc(); int r := c.add(1;2); } }"""
    expected = "Error on line 1 col 112: ;"
    assert Parser(source).parse() == expected
    
def test_085():  
    source = """class Test { int get() { return 42; } }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_086():
    source = """class Test { return I love TIKTOK!! }"""
    expected = "Error on line 1 col 13: return"
    assert Parser(source).parse() == expected

def test_087():  
    source = """ A := 1;  B := 2;"""
    expected = "Error on line 1 col 1: A"  
    assert Parser(source).parse() == expected
    
def test_088():
    source = """class Test {
        static void main() {
            Test obj := nil;
            if (obj != nil) then {
                obj.doSomething();
            }
        }
        void doSomething() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_089():
    source = """class Test {
        string str := "Line 1\\nLine 2\\tTabbed\\\"Quoted\\\"";
        static void main() {}
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_090():  
    source = """class Test {
        static void main() {
            int x := 5;
            {
                int y := 10;
                float z := 3.14;
                {
                    boolean flag := true;
                    x := y + z;
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_091():
    source = """class Complex {
        static void main() {
            int x := 0;
            for x := 1 to 3 do {
                {
                    int y := x * 2;
                    if (y > 4) then {
                        {
                            string msg := "Greater than 4";
                            io.writeStr(msg);
                        }
                    } else {
                        continue;
                    }
                }
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_092():
    source = """class IOTest {
        static void main() {
            int i := io.readInt();
            float f := io.readFloat();
            boolean b := io.readBool();
            string s := io.readStr();
            
            io.writeInt(i);
            io.writeIntLn(i);
            io.writeFloat(f);
            io.writeFloatLn(f);
            io.writeBool(b);
            io.writeBoolLn(b);
            io.writeStr(s);
            io.writeStrLn(s);
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_093():
    source = """class Recursive {
        int factorial(int n) {
            if (n <= 1) then return 1;
            else return n * this.factorial(n - 1);
        }
        static void main() {
            Recursive r := new Recursive();
            int result := r.factorial(5);
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
def test_094():
    source = """class Calculator {
        int add(int a; int b) { return a + b; }
        int add3(int a; int b; int c) { return a + b + c; }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
        
def test_095():  
    source = """class Node {
        Node next;
        Node getNext() { return this.next; }
        void setNext(Node n) { this.next := n; }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
def test_096():
    source = """class Test {
        string str;
        static void main() {
            Test t := new Test();
            t.str := "Line 1\\nLine 2\\tTabbed\\\"Quoted\\\"";
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_097():   
    source = """class Test {
        static void main() {
            {}
            { {} {} }
            if (true) then {} else {}
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_098():
    source = """class Test { return; }"""
    expected = "Error on line 1 col 13: return"""
    assert Parser(source).parse() == expected
    
def test_099():
    source = """class MathUtils {
        static int add(int a; int b) { return a + b; }
        int multiply(int a; int b) { return a * b; }
        static void main() {
            int sum := MathUtils.add(5, 3);
            MathUtils utils := new MathUtils();
            int product := utils.multiply(4, 6);
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_100(): 
    source = """class Test {
        float val1, val2, val3;
        static void main() {
            Test t := new Test();
            t.val1 := 1.23e5;
            t.val2 := 4.56E-3;
            t.val3 := 7.89e+2;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected
    
def test_101():
    source = """
    class MyClass extends BaseClass {
        int a;
        float b;

        MyClass(int a; float b) {
            this.a := a;
            this.b := b;
        }

        ~MyClass() {
            this.a := 0;
            this.b := 0.0;
        }

        int computeSum(int x; int y) {
            int result := x + y;
            if (result > 10) then {
                result := result * 2;
            } else {
                result := result - 2;
            }
            for i := 1 to 3 do {
                result := result + i;
            }
            return result;
        }

        static void main() {
            MyClass obj := new MyClass(5, 3.14);
            int total := obj.computeSum(obj.a, 7);
            return;
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected
