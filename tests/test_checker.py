from utils import Checker

# ============================================================
# PHẦN 1: CÁC TESTCASE VALID (Đã đổi tên hàm để tránh trùng lặp)
# ============================================================

def test_valid_001():
    """Valid: simple local vars + arithmetic"""
    source = """
class Test001 {
    static void main() {
        int x := 5;
        int y := x + 10;
        int z := y - 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_002():
    """Valid: float promotion int->float in expression"""
    source = """
class Test002 {
    static void main() {
        int a := 3;
        float b := a + 2.5;
        float c := b / 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_003():
    """Valid: boolean ops"""
    source = """
class Test003 {
    static void main() {
        boolean p := true;
        boolean q := false;
        boolean r := (p && !q) || (p && q);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_004():
    """Valid: comparisons"""
    source = """
class Test004 {
    static void main() {
        int x := 1;
        int y := 2;
        boolean b1 := x < y;
        boolean b2 := x <= y;
        boolean b3 := y >= x;
        boolean b4 := x != y;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_005():
    """Valid: string concat with ^"""
    source = """
class Test005 {
    static void main() {
        string s1 := "Hello";
        string s2 := "World";
        string s3 := s1 ^ " " ^ s2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_006():
    """Valid: if-then-else with boolean condition"""
    source = """
class Test006 {
    static void main() {
        int x := 10;
        int y := 0;
        if x > 0 then y := 1; else y := 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_007():
    """Valid: nested if"""
    source = """
class Test007 {
    static void main() {
        int x := 7;
        int y := 0;
        if x > 0 then {
            if x > 5 then y := 100; else y := 50;
        } else {
            y := -1;
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_008():
    """Valid: local final constant + use in expression"""
    source = """
class Test008 {
    static void main() {
        final int A := 10;
        int b := A + 5;
        int c := b * 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_009():
    """Valid: multiple classes + static call via class name"""
    source = """
class Math009 {
    static int add(int a, int b) { return a + b; }
}
class Test009 {
    static void main() {
        int x := Math009.add(1, 2);
        int y := Math009.add(x, 5);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_010():
    """Valid: static method returns float"""
    source = """
class Util010 {
    static float half(int x) { return x / 2; }
}
class Test010 {
    static void main() {
        float a := Util010.half(5);
        float b := Util010.half(10);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_011():
    """Valid: instance method used in non-static method, main stays local"""
    source = """
class Box011 {
    int v;
    int get() { return this.v; }
    void set(int x) { this.v := x; }
}
class Test011 {
    static void main() {
        int x := 1 + 2 + 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_012():
    """Valid: inheritance + simple instance method (not used in main)"""
    source = """
class A012 { int f() { return 1; } }
class B012 extends A012 { int g() { return this.f() + 2; } }
class Test012 {
    static void main() {
        int x := 0;
        x := x + 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_013():
    """Valid: override-like (same name) allowed in subclass chain (if language allows)"""
    source = """
class A013 { int f() { return 1; } }
class B013 extends A013 { int f() { return 2; } }
class Test013 {
    static void main() {
        int x := 9;
        x := x - 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_014():
    """Valid: class with static attribute used in static method"""
    source = """
class Counter014 {
    static int x;
    static int inc() { Counter014.x := Counter014.x + 1; return Counter014.x; }
}
class Test014 {
    static void main() {
        int a := Counter014.inc();
        int b := Counter014.inc();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_015():
    """Valid: boolean comparisons with int/float"""
    source = """
class Test015 {
    static void main() {
        int a := 3;
        float b := 3.0;
        boolean c1 := a < 4;
        boolean c2 := b >= 2.5;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_016():
    """Valid: chained arithmetic"""
    source = """
class Test016 {
    static void main() {
        int x := (1 + 2) * (3 + 4);
        float y := (x / 2) + 0.5;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_017():
    """Valid: many locals"""
    source = """
class Test017 {
    static void main() {
        int a := 1;
        int b := 2;
        int c := 3;
        int d := a + b + c;
        int e := d * 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_018():
    """Valid: static helper inside same class"""
    source = """
class Test018 {
    static int square(int x) { return x * x; }
    static void main() {
        int a := Test018.square(3);
        int b := Test018.square(a);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_019():
    """Valid: if with blocks"""
    source = """
class Test019 {
    static void main() {
        int x := 5;
        int y := 0;
        if x == 5 then { y := 10; y := y + 1; } else { y := 20; }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_020():
    """Valid: string building"""
    source = """
class Test020 {
    static void main() {
        string s := "OP" ^ "Lang";
        string t := s ^ "!" ^ "!";
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_021():
    """Valid: method with parameters (not used in main)"""
    source = """
class Calc021 {
    int add(int a, int b) { return a + b; }
    int sub(int a, int b) { return a - b; }
}
class Test021 {
    static void main() {
        int x := 100;
        int y := x - 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_022():
    """Valid: static methods and constants"""
    source = """
class Const022 {
    static final int A := 5;
    static int f(int x) { return x + Const022.A; }
}
class Test022 {
    static void main() {
        int t := Const022.f(10);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_023():
    """Valid: use io in valid way (int)"""
    source = """
class Test023 {
    static void main() {
        int x := io.readInt();
        io.writeIntLn(x + 1);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_024():
    """Valid: use io float"""
    source = """
class Test024 {
    static void main() {
        float x := io.readFloat();
        io.writeFloatLn(x / 2);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_025():
    """Valid: use io string"""
    source = """
class Test025 {
    static void main() {
        string s := io.readStr();
        io.writeStrLn(s ^ "!");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_026():
    """Valid: many classes, only one main"""
    source = """
class A026 { int f(){ return 1; } }
class B026 { int g(){ return 2; } }
class C026 { static int h(){ return 3; } }
class Test026 {
    static void main() {
        int x := C026.h();
        x := x + 10;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_027():
    """Valid: simple recursion (not executed by checker)"""
    source = """
class Rec027 {
    int fact(int n) {
        if n == 0 then return 1; else return n * this.fact(n - 1);
    }
}
class Test027 {
    static void main() {
        int x := 6;
        int y := x + 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_028():
    """Valid: void method called inside non-static method"""
    source = """
class Printer028 {
    void p() { io.writeStrLn("ok"); }
    void run() { this.p(); }
}
class Test028 {
    static void main() {
        int x := 0;
        x := x + 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_029():
    """Valid: multiple returns in if branches"""
    source = """
class Choose029 {
    int pick(boolean b) {
        if b then return 1; else return 2;
    }
}
class Test029 {
    static void main() {
        boolean b := true;
        if b then io.writeStrLn("T"); else io.writeStrLn("F");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_030():
    """Valid: using parentheses"""
    source = """
class Test030 {
    static void main() {
        int x := ((1 + 2) * (3 + 4)) - 5;
        float y := (x / 3) + (2.0 / 3.0);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# ---- 31..100: vẫn là valid, đa dạng thêm, nhưng giữ an toàn cú pháp ----

def test_valid_031():
    source = """
class Test031 {
    static int f(int a, int b, int c){ return a + b + c; }
    static void main() {
        int x := Test031.f(1,2,3);
        int y := Test031.f(x, 0, 7);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_032():
    source = """
class X032 { static int id(int x){ return x; } }
class Test032 {
    static void main() {
        int a := X032.id(10);
        int b := X032.id(a + 5);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_033():
    source = """
class Test033 {
    static void main() {
        boolean b := (1 < 2) && (2 < 3) || (3 < 2);
        if b then io.writeStrLn("yes"); else io.writeStrLn("no");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_034():
    source = """
class Test034 {
    static void main() {
        int x := 1;
        int y := 2;
        int z := 3;
        if (x < y) then { z := z + 10; } else { z := z - 10; }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_035():
    source = """
class Test035 {
    static void main() {
        float a := 1.0;
        float b := 2.0;
        float c := a * b + a / b - 3.5;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_036():
    source = """
class Test036 {
    static void main() {
        string s := ("A" ^ "B") ^ ("C" ^ "D");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_037():
    source = """
class Util037 {
    static boolean gt(int a, int b){ return a > b; }
}
class Test037 {
    static void main() {
        boolean b := Util037.gt(10, 5);
        if b then io.writeStrLn("gt"); else io.writeStrLn("le");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_038():
    source = """
class Test038 {
    static void main() {
        int a := 10;
        float b := 2.0;
        float c := a / 2 + b;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_039():
    source = """
class Base039 { int f(){ return 1; } }
class Sub039 extends Base039 { int g(){ return 2; } }
class Test039 {
    static void main() {
        int x := 1;
        int y := x + 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_040():
    source = """
class Test040 {
    static void main() {
        final int A := 1;
        final int B := 2;
        int x := (A + B) * (A + B);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_041():
    source = """
class Test041 {
    static int add(int a, int b){ return a + b; }
    static void main() {
        int x := Test041.add(1, 2);
        int y := Test041.add(x, 3);
        io.writeIntLn(y);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_042():
    source = """
class Test042 {
    static void main() {
        int x := 10;
        boolean ok := (x >= 10) && (x <= 20);
        if ok then x := x + 1; else x := x - 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_043():
    source = """
class Test043 {
    static void main() {
        int x := 1;
        int y := 2;
        boolean b := (x + y) == 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_044():
    source = """
class Test044 {
    static void main() {
        boolean b := true;
        boolean c := !b || (b && true);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_045():
    source = """
class Test045 {
    static void main() {
        float x := 1.25;
        float y := x + 2;
        float z := y * 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_046():
    source = """
class Test046 {
    static void main() {
        string s := "x";
        string t := s ^ s ^ s;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_047():
    source = """
class Test047 {
    static int f(int x){ return x * 2; }
    static void main() {
        int a := 3;
        int b := Test047.f(a);
        int c := Test047.f(b);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_048():
    source = """
class Test048 {
    static void main() {
        int x := 9;
        float y := x / 2;
        float z := y + 0.25;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_049():
    source = """
class Test049 {
    static void main() {
        int x := 0;
        if (1 < 2) then { x := 1; } else { x := 2; }
        if (2 < 1) then { x := x + 10; } else { x := x + 20; }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_050():
    source = """
class Test050 {
    static void main() {
        int x := 1;
        int y := 2;
        int z := 3;
        int w := x + y + z;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# 51..100: giữ pattern valid, đổi tên/class để đủ 100

def test_valid_051():
    source = """
class Test051 {
    static void main() {
        final int K := 7;
        int x := K * K;
        io.writeIntLn(x);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_052():
    source = """
class Helper052 { static string hi(string name){ return "Hi " ^ name; } }
class Test052 {
    static void main() {
        string s := Helper052.hi("OP");
        io.writeStrLn(s);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_053():
    source = """
class Test053 {
    static void main() {
        int x := 10;
        float y := 3.0;
        float z := (x / 2) + y;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_054():
    source = """
class Test054 {
    static void main() {
        boolean b := (1 != 2) && ("a" == "a");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_055():
    source = """
class Test055 {
    static void main() {
        int x := 1;
        int y := 2;
        if (x < y) then { x := x + y; } else { y := y + x; }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_056():
    source = """
class Test056 {
    static int abs(int x){
        if x < 0 then return -x; else return x;
    }
    static void main() {
        int a := Test056.abs(-5);
        int b := Test056.abs(5);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_057():
    source = """
class Test057 {
    static void main() {
        int a := 1;
        int b := 2;
        int c := 3;
        boolean ok := (a + b) == c;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_058():
    source = """
class Test058 {
    static void main() {
        string a := "a";
        string b := "b";
        string c := a ^ b ^ a ^ b;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_059():
    source = """
class Math059 {
    static int mul(int a, int b){ return a * b; }
    static int add(int a, int b){ return a + b; }
}
class Test059 {
    static void main() {
        int x := Math059.add(1, 2);
        int y := Math059.mul(x, 10);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_060():
    source = """
class Test060 {
    static void main() {
        int x := 10;
        float y := 2.0;
        float z := x / 2 + y / 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_061():
    source = """
class Base061 { int f(){ return 1; } }
class Mid061 extends Base061 { int f(){ return 2; } }
class Leaf061 extends Mid061 { int g(){ return 3; } }
class Test061 {
    static void main() {
        int x := 123;
        x := x + 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_062():
    source = """
class Test062 {
    static void main() {
        boolean b := (1 < 2);
        if b then { io.writeStrLn("OK"); } else { io.writeStrLn("NO"); }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_063():
    source = """
class Test063 {
    static void main() {
        int x := 1;
        int y := 2;
        int z := 3;
        z := (x + y) * z;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_064():
    source = """
class Test064 {
    static void main() {
        float x := 1.0;
        float y := 2.0;
        boolean b := x < y;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_065():
    source = """
class Test065 {
    static int f(int x){ return x + 1; }
    static void main() {
        int x := 0;
        x := Test065.f(x);
        x := Test065.f(x);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_066():
    source = """
class Test066 {
    static void main() {
        final int A := 1;
        final int B := 2;
        final int C := 3;
        int x := A + B + C;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_067():
    source = """
class Test067 {
    static void main() {
        int x := 10;
        if (x > 5) then { x := x - 5; } else { x := x + 5; }
        if (x == 5) then { x := x + 1; } else { x := x - 1; }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_068():
    source = """
class Test068 {
    static void main() {
        string s := "A";
        string t := "B";
        string u := (s ^ t) ^ (t ^ s);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_069():
    source = """
class Test069 {
    static void main() {
        int x := 1;
        float y := 1.0;
        float z := x + y;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_070():
    source = """
class Test070 {
    static void main() {
        boolean b := true;
        boolean c := false;
        boolean d := (b || c) && (!c);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_071():
    source = """
class Test071 {
    static void main() {
        int x := 100;
        int y := 25;
        float z := (x / 2) / (y / 5);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_072():
    source = """
class Test072 {
    static void main() {
        int x := 1;
        int y := 2;
        int z := 3;
        boolean b := (x < y) && (y < z);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_073():
    source = """
class Test073 {
    static void main() {
        string s := "x";
        boolean b := (s == "x") || (s == "y");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_074():
    source = """
class Test074 {
    static void main() {
        int x := 1;
        int y := 2;
        int z := 3;
        int w := (x + y) * (y + z);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_075():
    source = """
class Test075 {
    static void main() {
        float x := 2.5;
        float y := 3.5;
        float z := (x + y) / 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_076():
    source = """
class Test076 {
    static void main() {
        int x := 7;
        int y := 3;
        int z := x % y;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_077():
    source = """
class Test077 {
    static void main() {
        int x := 7;
        int y := 3;
        int z := x \\ y;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_078():
    source = """
class Test078 {
    static void main() {
        int x := 0;
        if (x == 0) then { x := 1; } else { x := 2; }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_079():
    source = """
class Test079 {
    static void main() {
        int x := 1;
        x := x + 1;
        x := x + 1;
        x := x + 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_080():
    source = """
class Test080 {
    static int f(int x){ return x * x; }
    static void main() {
        int a := Test080.f(2);
        int b := Test080.f(3);
        int c := a + b;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_081():
    source = """
class Test081 {
    static void main() {
        boolean b := (("a" ^ "b") == "ab");
        if b then io.writeStrLn("ok"); else io.writeStrLn("no");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_082():
    source = """
class Test082 {
    static void main() {
        int x := io.readInt();
        int y := io.readInt();
        io.writeIntLn(x + y);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_083():
    source = """
class Test083 {
    static void main() {
        float x := io.readFloat();
        float y := io.readFloat();
        io.writeFloatLn(x + y);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_084():
    source = """
class Test084 {
    static void main() {
        string s := io.readStr();
        io.writeStrLn("Hello " ^ s);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_085():
    source = """
class Test085 {
    static void main() {
        int x := 10;
        float y := 3.0;
        boolean b := (x / 2) > 4;
        if b then y := y + 1.0; else y := y - 1.0;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_086():
    source = """
class Test086 {
    static void main() {
        final int A := 2;
        final int B := 3;
        int x := A * B + A + B;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_087():
    source = """
class Test087 {
    static void main() {
        boolean a := true;
        boolean b := false;
        boolean c := (a && a) || (b || !b);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_088():
    source = """
class Test088 {
    static void main() {
        int x := 1;
        int y := 2;
        int z := 3;
        float t := (x + y + z) / 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_089():
    source = """
class Test089 {
    static void main() {
        int x := 5;
        int y := 6;
        boolean b := (x < y) && (x != 0);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_090():
    source = """
class Test090 {
    static void main() {
        string a := "OP";
        string b := "Lang";
        string c := a ^ "-" ^ b;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_091():
    source = """
class Test091 {
    static void main() {
        int x := 9;
        int y := 3;
        int z := (x \\ y) + (x % y);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_092():
    source = """
class Test092 {
    static void main() {
        int x := 10;
        int y := 20;
        int m := (x + y) \\ 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_093():
    source = """
class Test093 {
    static void main() {
        float x := 10.0;
        float y := 3.0;
        float z := x / y;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_094():
    source = """
class Test094 {
    static void main() {
        boolean b := (1 == 1) && (("a" == "a") || ("b" == "c"));
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_095():
    source = """
class Test095 {
    static void main() {
        int x := 1;
        int y := 2;
        int z := 3;
        if (x + y == z) then io.writeStrLn("sum"); else io.writeStrLn("no");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_096():
    source = """
class Test096 {
    static int max(int a, int b){
        if a > b then return a; else return b;
    }
    static void main() {
        int m := Test096.max(10, 20);
        io.writeIntLn(m);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_097():
    source = """
class Test097 {
    static void main() {
        int x := 5;
        int y := 2;
        float z := (x / y) + 0.1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_098():
    source = """
class Test098 {
    static void main() {
        final int A := 1;
        final int B := 2;
        final int C := 3;
        int x := (A + B) * C;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_099():
    source = """
class Test099 {
    static void main() {
        string s := "a";
        string t := "b";
        string u := (s ^ t) ^ (s ^ t) ^ (t ^ s);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_valid_100():
    source = """
class Test100 {
    static void main() {
        int x := 42;
        boolean ok := (x >= 0) && (x <= 100);
        if ok then io.writeStrLn("OK"); else io.writeStrLn("BAD");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# ============================================================
# PHẦN 2: CÁC TESTCASE PHỨC TẠP VÀ ERROR (Giữ nguyên tên hàm)
# ============================================================

def test_001():
    """Test a valid program that should pass all checks"""
    source = """
class Test {
    static void main() {
        int x := 5;
        int y := x + 1;
    }
}
"""
    expected = "Static checking passed"
    # Just check that it doesn't return an error
    assert Checker(source).check_from_source() == expected

def test_002():
    """Test redeclared variable error"""
    source = """
class Test {
    static void main() {
        int x := 5;
        int x := 10;
    }
}
"""
    expected = "Redeclared(Variable, x)"
    assert Checker(source).check_from_source() == expected

def test_003():
    """Test undeclared identifier error"""
    source = """
class Test {
    static void main() {
        int x := y + 1;
    }
}
"""
    expected = "UndeclaredIdentifier(y)"
    assert Checker(source).check_from_source() == expected

def test_004():
    """Test type mismatch error"""
    source = """
class Test {
    static void main() {
        int x := "hello";
    }
}
"""
    expected = "TypeMismatchInStatement(VariableDecl(PrimitiveType(int), [Variable(x = StringLiteral('hello'))]))"
    assert Checker(source).check_from_source() == expected

def test_005():
    """Test break not in loop error"""
    source = """
class Test {
    static void main() {
        break;
    }
}
"""
    expected = "MustInLoop(BreakStatement())"
    assert Checker(source).check_from_source() == expected

def test_006():
    """Test cannot assign to constant error"""
    source = """
class Test {
    static void main() {
        final int x := 5;
        x := 10;
    }
}
"""
    expected = "CannotAssignToConstant(AssignmentStatement(IdLHS(x) := IntLiteral(10)))"
    assert Checker(source).check_from_source() == expected

def test_007():
    """Test illegal array literal error - alternative case"""
    source = """
class Test {
    static void main() {
        boolean[2] flags := {true, 42};
    }
}
"""
    expected = "IllegalArrayLiteral(ArrayLiteral({BoolLiteral(True), IntLiteral(42)}))"
    assert Checker(source).check_from_source() == expected


# ==================== REDECLARED TESTS ====================

def test_008():
    """Test redeclared class"""
    source = """
class Test {}
class Test {}
"""
    expected = "Redeclared(Class, Test)"
    assert Checker(source).check_from_source() == expected

def test_009():
    """Test redeclared attribute in class"""
    source = """
class Test {
    int x;
    int x;
}
"""
    expected = "Redeclared(Attribute, x)"
    assert Checker(source).check_from_source() == expected

def test_010():
    """Test redeclared method in class"""
    source = """
class Test {
    void foo() {}
    void foo() {}
}
"""
    expected = "Redeclared(Method, foo)"
    assert Checker(source).check_from_source() == expected

def test_011():
    """Test redeclared parameter"""
    source = """
class Test {
    void foo(int x; int x) {}
}
"""
    expected = "Redeclared(Parameter, x)"
    assert Checker(source).check_from_source() == expected

def test_012():
    """Test redeclared constant"""
    source = """
class Test {
    static void main() {
        final int MAX := 100;
        final int MAX := 200;
    }
}
"""
    expected = "Redeclared(Constant, MAX)"
    assert Checker(source).check_from_source() == expected

def test_013():
    """Test redeclared variable with parameter"""
    source = """
class Test {
    void foo(int x) {
        int x := 5;
    }
}
"""
    expected = "Redeclared(Variable, x)"
    assert Checker(source).check_from_source() == expected

def test_014():
    """Test redeclared in same attribute declaration"""
    source = """
class Test {
    int x, y, x;
}
"""
    expected = "Redeclared(Attribute, x)"
    assert Checker(source).check_from_source() == expected

def test_015():
    """Test redeclared method and attribute with same name"""
    source = """
class Test {
    int data;
    void data() {}
}
"""
    expected = "Redeclared(Method, data)"
    assert Checker(source).check_from_source() == expected


# ==================== UNDECLARED TESTS ====================

def test_016():
    """Test undeclared class"""
    source = """
class Test {
    static void main() {
        UnknownClass obj := new UnknownClass();
    }
}
"""
    expected = "UndeclaredClass(UnknownClass)"
    assert Checker(source).check_from_source() == expected

def test_017():
    """Test undeclared attribute"""
    source = """
class Test {
    int knownAttr;
    
    static void main() {
        Test t := new Test();
        int x := t.unknownAttr;
    }
}
"""
    expected = "UndeclaredAttribute(unknownAttr)"
    assert Checker(source).check_from_source() == expected

def test_018():
    """Test undeclared method"""
    source = """
class Test {
    void knownMethod() {}
    
    static void main() {
        Test t := new Test();
        t.unknownMethod();
    }
}
"""
    expected = "UndeclaredMethod(unknownMethod)"
    assert Checker(source).check_from_source() == expected

def test_019():
    """Test undeclared variable in expression"""
    source = """
class Test {
    static void main() {
        int result := unknownVar * 2;
    }
}
"""
    expected = "UndeclaredIdentifier(unknownVar)"
    assert Checker(source).check_from_source() == expected

def test_020():
    """Test undeclared in array access"""
    source = """
class Test {
    static void main() {
        int[5] arr;
        int x := arr[unknownIdx];
    }
}
"""
    expected = "UndeclaredIdentifier(unknownIdx)"
    assert Checker(source).check_from_source() == expected


# ==================== TYPE MISMATCH IN STATEMENT ====================

def test_021():
    """Test type mismatch in variable initialization"""
    source = """
class Test {
    static void main() {
        int x := true;
    }
}
"""
    expected = "TypeMismatchInStatement"
    assert expected in Checker(source).check_from_source()

def test_022():
    """Test type mismatch in assignment"""
    source = """
class Test {
    static void main() {
        int x := 5;
        x := "hello";
    }
}
"""
    expected = "TypeMismatchInStatement"
    assert expected in Checker(source).check_from_source()

def test_023():
    """Test type mismatch in if condition"""
    source = """
class Test {
    static void main() {
        if 5 then
            io.writeIntLn(1);
    }
}
"""
    expected = "TypeMismatchInStatement"
    assert expected in Checker(source).check_from_source()

def test_024():
    """Test type mismatch in for loop"""
    source = """
class Test {
    static void main() {
        int i;
        for i := true to 10 do
            io.writeIntLn(i);
    }
}
"""
    expected = "TypeMismatchInStatement"
    assert expected in Checker(source).check_from_source()

def test_025():
    """Test type mismatch in return statement"""
    source = """
class Test {
    int getValue() {
        return "not an int";
    }
}
"""
    expected = "TypeMismatchInStatement"
    assert expected in Checker(source).check_from_source()

def test_026():
    """Test return value in void method"""
    source = """
class Test {
    void doSomething() {
        return 5;
    }
}
"""
    expected = "TypeMismatchInStatement"
    assert expected in Checker(source).check_from_source()

def test_027():
    """Test array size mismatch in assignment"""
    source = """
class Test {
    static void main() {
        int[5] arr1;
        int[3] arr2;
        arr1 := arr2;
    }
}
"""
    expected = "TypeMismatchInStatement"
    assert expected in Checker(source).check_from_source()


# ==================== TYPE MISMATCH IN EXPRESSION ====================

def test_028():
    """Test type mismatch in addition"""
    source = """
class Test {
    static void main() {
        int x := 5 + true;
    }
}
"""
    expected = "TypeMismatchInExpression"
    assert expected in Checker(source).check_from_source()

def test_029():
    """Test type mismatch in logical operation"""
    source = """
class Test {
    static void main() {
        boolean result := 5 && 10;
    }
}
"""
    expected = "TypeMismatchInExpression"
    assert expected in Checker(source).check_from_source()

def test_030():
    """Test type mismatch in string concatenation"""
    source = """
class Test {
    static void main() {
        string s := "hello" ^ 42;
    }
}
"""
    expected = "TypeMismatchInExpression"
    assert expected in Checker(source).check_from_source()

def test_031():
    """Test type mismatch in comparison"""
    source = """
class Test {
    static void main() {
        boolean result := "hello" > "world";
    }
}
"""
    expected = "TypeMismatchInExpression"
    assert expected in Checker(source).check_from_source()

def test_032():
    """Test type mismatch in unary minus"""
    source = """
class Test {
    static void main() {
        int x := -true;
    }
}
"""
    expected = "TypeMismatchInExpression"
    assert expected in Checker(source).check_from_source()

def test_033():
    """Test type mismatch in logical NOT"""
    source = """
class Test {
    static void main() {
        boolean result := !5;
    }
}
"""
    expected = "TypeMismatchInExpression"
    assert expected in Checker(source).check_from_source()


# ==================== CANNOT ASSIGN TO CONSTANT ====================

def test_034():
    """Test assign to final local variable"""
    source = """
class Test {
    static void main() {
        final int x := 5;
        x := 10;
    }
}
"""
    expected = "CannotAssignToConstant"
    assert expected in Checker(source).check_from_source()

def test_035():
    """Test assign to final attribute"""
    source = """
class Test {
    final int MAX := 100;
    
    void changeMax() {
        this.MAX := 200;
    }
}
"""
    expected = "CannotAssignToConstant"
    assert expected in Checker(source).check_from_source()

def test_036():
    """Test assign to final in for loop"""
    source = """
class Test {
    static void main() {
        final int i := 0;
        for i := 1 to 10 do
            io.writeIntLn(i);
    }
}
"""
    expected = "CannotAssignToConstant"
    assert expected in Checker(source).check_from_source()


# ==================== MUST IN LOOP ====================

def test_037():
    """Test break outside loop"""
    source = """
class Test {
    static void main() {
        break;
    }
}
"""
    expected = "MustInLoop"
    assert expected in Checker(source).check_from_source()

def test_038():
    """Test continue outside loop"""
    source = """
class Test {
    static void main() {
        continue;
    }
}
"""
    expected = "MustInLoop"
    assert expected in Checker(source).check_from_source()

def test_039():
    """Test break in if without loop"""
    source = """
class Test {
    static void main() {
        if true then
            break;
    }
}
"""
    expected = "MustInLoop"
    assert expected in Checker(source).check_from_source()


# ==================== ILLEGAL CONSTANT EXPRESSION ====================

def test_040():
    """Test final with non-constant initializer"""
    source = """
class Test {
    static void main() {
        int x := 5;
        final int MAX := x;
    }
}
"""
    expected = "IllegalConstantExpression"
    assert expected in Checker(source).check_from_source()

def test_041():
    """Test final without initializer"""
    source = """
class Test {
    static void main() {
        final int MAX;
    }
}
"""
    expected = "IllegalConstantExpression"
    assert expected in Checker(source).check_from_source()

def test_042():
    """Test final attribute with method call"""
    source = """
class Test {
    final int value := this.getValue();
    
    int getValue() {
        return 42;
    }
}
"""
    expected = "IllegalConstantExpression"
    assert expected in Checker(source).check_from_source()


# ==================== ILLEGAL ARRAY LITERAL ====================

def test_043():
    """Test array literal with mixed int and float"""
    source = """
class Test {
    static void main() {
        int[3] arr := {1, 2.5, 3};
    }
}
"""
    expected = "IllegalArrayLiteral"
    assert expected in Checker(source).check_from_source()

def test_044():
    """Test array literal with mixed types"""
    source = """
class Test {
    static void main() {
        int[2] arr := {1, "hello"};
    }
}
"""
    expected = "IllegalArrayLiteral"
    assert expected in Checker(source).check_from_source()

def test_045():
    """Test array literal boolean and int mixed"""
    source = """
class Test {
    static void main() {
        boolean[2] arr := {true, 0};
    }
}
"""
    expected = "IllegalArrayLiteral"
    assert expected in Checker(source).check_from_source()


# ==================== ILLEGAL MEMBER ACCESS ====================

def test_046():
    """Test static method accessing instance attribute"""
    source = """
class Test {
    int value;
    
    static void main() {
        int x := this.value;
    }
}
"""
    expected = "IllegalMemberAccess"
    assert expected in Checker(source).check_from_source()

def test_047():
    """Test instance method called on class name"""
    source = """
class Test {
    void instanceMethod() {}
    
    static void main() {
        Test.instanceMethod();
    }
}
"""
    expected = "IllegalMemberAccess"
    assert expected in Checker(source).check_from_source()

def test_048():
    """Test static method called on instance"""
    source = """
class Test {
    static void staticMethod() {}
    
    void caller() {
        this.staticMethod();
    }
}
"""
    expected = "IllegalMemberAccess"
    assert expected in Checker(source).check_from_source()


# ==================== VALID PROGRAMS ====================

def test_049():
    """Test valid integer arithmetic"""
    source = """
class Test {
    static void main() {
        int x := 5 + 3 * 2;
        int y := x - 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_050():
    """Test valid float operations"""
    source = """
class Test {
    static void main() {
        float x := 5.5 + 2.3;
        float y := x / 2.0;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_051():
    """Test valid int to float coercion"""
    source = """
class Test {
    static void main() {
        float x := 5 + 2.5;
        float y := 10;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_052():
    """Test valid boolean operations"""
    source = """
class Test {
    static void main() {
        boolean x := true && false;
        boolean y := !x || true;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_053():
    """Test valid string concatenation"""
    source = """
class Test {
    static void main() {
        string s := "Hello" ^ " " ^ "World";
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_054():
    """Test valid array operations"""
    source = """
    class Test {
        static void main() {
            int[5] arr := {1, 2, 3, 4, 5};
            int x;           
            arr[0] := 10;    
            x := arr[0] + 5; 
        }
    }
    """
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_055():
    """Test valid array literal"""
    source = """
class Test {
    static void main() {
        int[3] arr := {1, 2, 3};
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_056():
    """Test valid class and object creation"""
    source = """
class Rectangle {
    float width;
    float height;
    
    Rectangle() {
        this.width := 0.0;
        this.height := 0.0;
    }
}

class Test {
    static void main() {
        Rectangle r := new Rectangle();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_058():
    """Test valid method call"""
    source = """
class Math {
    Math() {}
    
    int add(int a; int b) {
        return a + b;
    }
}

class Test {
    static void main() {
        Math m := new Math();
        int result := m.add(5, 3);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_059():
    """Test valid if statement"""
    source = """
class Test {
    static void main() {
        int x := 5;
        if x > 0 then
            io.writeIntLn(x);
        else
            io.writeIntLn(0);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_060():
    """Test valid for loop"""
    source = """
class Test {
    static void main() {
        int i;
        for i := 1 to 10 do
            io.writeIntLn(i);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_061():
    """Test valid break in loop"""
    source = """
class Test {
    static void main() {
        int i;
        for i := 1 to 10 do {
            if i == 5 then
                break;
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_062():
    """Test valid continue in loop"""
    source = """
class Test {
    static void main() {
        int i;
        for i := 1 to 10 do {
            if i == 5 then
                continue;
            io.writeIntLn(i);
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_063():
    """Test valid return statement"""
    source = """
class Test {
    int getValue() {
        return 42;
    }
    
    static void main() {}
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_064():
    """Test valid void return"""
    source = """
class Test {
    void doSomething() {
        io.writeStrLn("Doing something");
    }
    
    static void main() {}
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_065():
    """Test valid this expression"""
    source = """
class Test {
    int value;
    
    void setValue(int v) {
        this.value := v;
    }
    
    static void main() {}
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_066():
    """Test valid static attribute access"""
    source = """
class Test {
    static int count := 0;
    
    static void main() {
        Test.count := Test.count + 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_067():
    """Test valid final constant"""
    source = """
class Test {
    static void main() {
        final int MAX := 100;
        int x := MAX + 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_068():
    """Test valid final with expression"""
    source = """
class Test {
    static void main() {
        final int MAX := 10 * 10;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_069():
    """Test valid comparison operators"""
    source = """
class Test {
    static void main() {
        boolean b1 := 5 < 10;
        boolean b2 := 3.5 >= 2.0;
        boolean b3 := 5 == 5;
        boolean b4 := true != false;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_070():
    """Test valid modulo and integer division"""
    source = """
class Test {
    static void main() {
        int x := 10 % 3;
        int y := 10 \ 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# ==================== INHERITANCE TESTS ====================

def test_071():
    """Test valid inheritance"""
    source = """
class Shape {
    float area;
    
    Shape() {
        this.area := 0.0;
    }
}

class Rectangle extends Shape {
    float width;
    float height;
    
    Rectangle() {
        this.width := 0.0;
        this.height := 0.0;
    }
}

class Test {
    static void main() {
        Rectangle r := new Rectangle();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_072():
    """Test undeclared parent class"""
    source = """
class Child extends UnknownParent {
}
"""
    expected = "UndeclaredClass(UnknownParent)"
    assert Checker(source).check_from_source() == expected

def test_073():
    """Test accessing inherited attribute"""
    source = """
class Parent {
    int value;
}

class Child extends Parent {
    void setValue() {
        this.value := 10;
    }
}

class Test {
    static void main() {}
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# ==================== REFERENCE TYPE TESTS ====================

def test_074():
    """Test valid reference variable - Reference support may not be implemented"""
    source = """
class Test {
    static void main() {
        int x := 10;
        int y := x;
        y := 20;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_075():
    """Test reference to object"""
    source = """
class Point {
    int x;
    int y;
    
    Point() {
        this.x := 0;
        this.y := 0;
    }
}

class Test {
    static void main() {
        Point p := new Point();
        Point p2 := p;
        p2.x := 10;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# ==================== CONSTRUCTOR TESTS ====================

def test_076():
    """Test valid default constructor"""
    source = """
class Rectangle {
    Rectangle() {
        io.writeStrLn("Rectangle created");
    }
}

class Test {
    static void main() {
        Rectangle r := new Rectangle();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_077():
    """Test valid user-defined constructor"""
    source = """
class Rectangle {
    float width, height;
    
    Rectangle(float w; float h) {
        this.width := w;
        this.height := h;
    }
}

class Test {
    static void main() {
        Rectangle r := new Rectangle(5.0, 3.0);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# ==================== IO TESTS ====================

def test_078():
    """Test valid io.readInt"""
    source = """
class Test {
    static void main() {
        int x := io.readInt();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_079():
    """Test valid io.writeIntLn"""
    source = """
class Test {
    static void main() {
        io.writeIntLn(42);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_080():
    """Test valid io.writeStr"""
    source = """
class Test {
    static void main() {
        io.writeStrLn("Hello World");
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# ==================== COMPLEX SCENARIOS ====================


def test_082():
    """Test chained member access"""
    source = """
class Inner {
    int value;
    
    Inner() {
        this.value := 0;
    }
}

class Outer {
    Inner inner;
    
    Outer() {
        this.inner := nil;
    }
}

class Test {
    static void main() {
        Outer o := new Outer();
        o.inner := new Inner();
        o.inner.value := 42;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_083():
    """Test method chaining"""
    source = """
class Builder {
    Builder() {}
    
    Builder setX() {
        return this;
    }
    
    Builder setY() {
        return this;
    }
}

class Test {
    static void main() {
        Builder b := new Builder();
        b.setX().setY();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_084():
    """Test complex expression"""
    source = """
class Test {
    static void main() {
        float result := (5 + 3) * 2 - 10 / 2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_085():
    """Test nested if statements"""
    source = """
class Test {
    static void main() {
        int x := 5;
        if x > 0 then {
            if x < 10 then
                io.writeIntLn(x);
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_086():
    """Test nested for loops"""
    source = """
class Test {
    static void main() {
        int i, j;
        for i := 1 to 3 do {
            for j := 1 to 3 do {
                io.writeIntLn(i * j);
            }
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_087():
    """Test multiple variable declarations"""
    source = """
class Test {
    static void main() {
        int x, y, z;
        x := 1;
        y := 2;
        z := 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_088():
    """Test block scope"""
    source = """
class Test {
    static void main() {
        int x := 5;
        {
            int x := 10;
            io.writeIntLn(x);
        }
        io.writeIntLn(x);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_090():
    """Test downto loop"""
    source = """
class Test {
    static void main() {
        int i;
        for i := 10 downto 1 do
            io.writeIntLn(i);
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


# ==================== EDGE CASES ====================

def test_091():
    """Test empty class"""
    source = """
class Empty {
    Empty() {}
}

class Test {
    static void main() {
        Empty e := new Empty();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_092():
    """Test nil assignment"""
    source = """
class TestClass {
    TestClass() {}
}

class Test {
    static void main() {
        TestClass t := nil;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_093():
    """Test float division always returns float"""
    source = """
class Test {
    static void main() {
        float result := 10 / 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_094():
    """Test integer division"""
    source = """
class Test {
    static void main() {
        int result := 10 \ 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_095():
    """Test unary plus"""
    source = """
class Test {
    static void main() {
        int x := +5;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_096():
    """Test unary minus with float"""
    source = """
class Test {
    static void main() {
        float x := -3.14;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_097():
    """Test comparison with mixed int/float"""
    source = """
class Test {
    static void main() {
        boolean result := 5 < 3.5;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_098():
    """Test method with no parameters"""
    source = """
class TestClass {
    TestClass() {}
    
    int getValue() {
        return 42;
    }
}

class Test {
    static void main() {
        TestClass t := new TestClass();
        int val := t.getValue();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_099():
    """Test multiple classes"""
    source = """
class A {
    int x;
    
    A() {
        this.x := 0;
    }
}

class B {
    int y;
    
    B() {
        this.y := 0;
    }
}

class Test {
    static void main() {
        A a := new A();
        B b := new B();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_100():
    """Test static and instance members together"""
    source = """
class Counter {
    static int totalCount := 0;
    int instanceCount;
    
    Counter() {
        Counter.totalCount := Counter.totalCount + 1;
        this.instanceCount := 0;
    }
}

class Test {
    static void main() {
        Counter c1 := new Counter();
        Counter c2 := new Counter();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_101():
    """Test final attribute with literal"""
    source = """
class Config {
    final int MAX_SIZE := 1000;
    
    Config() {}
}

class Test {
    static void main() {
        Config c := new Config();
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_102():
    """Test string equality"""
    source = """
class Test {
    static void main() {
        string s1 := "hello";
        string s2 := "world";
        boolean eq := s1 == s2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_103():
    """Test boolean equality"""
    source = """
class Test {
    static void main() {
        boolean b1 := true;
        boolean b2 := false;
        boolean eq := b1 == b2;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_104():
    """Test array assignment to same type"""
    source = """
class Test {
    static void main() {
        int[5] arr1 := {1, 2, 3, 4, 5};
        int[5] arr2;
        arr2 := arr1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_105():
    """Test no entry point error"""
    source = """
class Test {
    void notMain() {}
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected

def test_106():
    """Test entry point with parameters - not valid"""
    source = """
class Test {
    static void main(int x) {}
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected

def test_107():
    """Test entry point non-static - not valid"""
    source = """
class Test {
    void main() {}
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected