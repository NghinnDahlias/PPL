from utils import Tokenizer


def test_001():
    """Test basic identifier tokenization"""
    source = "abc"
    expected = "abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_002():
    """Test keywords recognition"""
    source = "class extends static final if else for do then to downto new this void boolean int float string true false nil break continue return"
    expected = "class,extends,static,final,if,else,for,do,then,to,downto,new,this,void,boolean,int,float,string,true,false,nil,break,continue,return,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_003():
    """Test integer literals"""
    source = "42 0 255 2500"
    expected = "42,0,255,2500,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_004():
    """Test float literals"""
    source = "9.0 12e8 1. 0.33E-3 128e+42"
    expected = "9.0,12e8,1.,0.33E-3,128e+42,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_005():
    """Test boolean literals"""
    source = "true false"
    expected = "true,false,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_006():
    """Test unclosed string literal error"""
    source = '"Hello World'
    expected = "Unclosed String: Hello World"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_007():
    """Test illegal escape sequence error"""
    source = '"Hello \\x World"'
    expected = "Illegal Escape In String: Hello \\x"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_008():
    """Test error character (non-ASCII or invalid character)"""
    source = "int x := 5; @ invalid"
    expected = "int,x,:=,5,;,Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_009():
    """Test valid string literals with escape sequences"""
    source = '"This is a string containing tab \\t" "He asked me: \\"Where is John?\\""'
    expected = "This is a string containing tab \\t,He asked me: \\\"Where is John?\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_009a():
    """Test string literals return content without quotes"""
    source = '"Hello World"'
    expected = "Hello World,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_009b():
    """Test empty string literal"""
    source = '""'
    expected = ",EOF"  # Empty string content
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_010():
    """Test operators and separators"""
    source = "+ - * / \\ % == != < <= > >= && || ! := ^ new . ( ) [ ] { } , ; :"
    expected = "+,-,*,/,\\,%,==,!=,<,<=,>,>=,&&,||,!,:=,^,new,.,(,),[,],{,},,,;,:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_011():
    """Test identifier vs keyword distinction"""
    source = "classname class className extends_this"
    expected = "classname,class,className,extends_this,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_012():
    """Test underscore in identifiers"""
    source = "_var __var var_ var_name _123 a_b_c"
    expected = "_var,__var,var_,var_name,_123,a_b_c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_013():
    """Test single digit integers"""
    source = "0 1 2 3 4 5 6 7 8 9"
    expected = "0,1,2,3,4,5,6,7,8,9,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_014():
    """Test float literals - decimal with fraction"""
    source = "9.0 1.5 0.33 123.456"
    expected = "9.0,1.5,0.33,123.456,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_015():
    """Test float literals - decimal point only"""
    source = "1. 42. 0."
    expected = "1.,42.,0.,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_016():
    """Test float literals - exponent only"""
    source = "12e8 5E10 123e+5 456E-3"
    expected = "12e8,5E10,123e+5,456E-3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_017():
    """Test float literals - decimal with exponent"""
    source = "0.33E-3 128.5e+42 9.0e10"
    expected = "0.33E-3,128.5e+42,9.0e10,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_018():
    """Test invalid float patterns (should be tokenized as separate tokens)"""
    source = ".12 143e"
    expected = ".,12,143,e,EOF"  # These should NOT be float literals
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_019():
    """Test boolean in expressions"""
    source = "x := true; y := false;"
    expected = "x,:=,true,;,y,:=,false,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_020():
    """Test basic string literals"""
    source = '"Hello World" "OPLang"'
    expected = "Hello World,OPLang,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_021():
    """Test string with valid escape sequences"""
    source = '"This is a string containing tab \\t"'
    expected = "This is a string containing tab \\t,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_022():
    """Test string with all valid escape sequences"""
    source = '"\\b\\f\\r\\n\\t\\"\\\\"'
    expected = "\\b\\f\\r\\n\\t\\\"\\\\,EOF"

    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_023():
    """Test string with quotes"""
    source = '"He asked me: \\"Do you like PPL?\\""'
    expected = "He asked me: \\\"Do you like PPL?\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_024():
    """Test string with escaped quotes"""
    source = '"I said: \\"Yasss \\"I like it most!\\"\\""'
    expected = "I said: \\\"Yasss \\\"I like it most!\\\"\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_025():
    """Test unclosed string with newline"""
    source = '"Hello\nWorld"'
    expected = "Unclosed String: Hello\n"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
    
def test_026():
    """Test unclosed string with escape sequences"""
    source = '"Hello \\n World'
    expected = "Unclosed String: Hello \\n World"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_027():
    """Test illegal escape sequence"""
    source = '"Hello \\x World"'
    expected = "Illegal Escape In String: Hello \\x"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_028():
    """Test string with multiple backslashes"""
    source = '"Hello\\\\"'
    expected = 'Hello\\\\,EOF'  # nội dung chuỗi sau khi tokenize
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_029():
    """Test multiple illegal escapes"""
    source = '"\\x\\y\\z"'
    expected = "Illegal Escape In String: \\x"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_030():
    """Test arithmetic operators"""
    source = "+ - * / \\ %"
    expected = "+,-,*,/,\\,%,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_031(): 
    """Test comparison operators"""
    source = "== != < <= > >="
    expected = "==,!=,<,<=,>,>=,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_032():
    """Test logical operators"""
    source = "&& || !"
    expected = "&&,||,!,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_033():
    """Test assignment and other operators"""
    source = ":= ^ new"
    expected = ":=,^,new,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_034():
    """Test operator precedence tokens"""
    source = "a+b*c/d"
    expected = "a,+,b,*,c,/,d,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_035():
    """Test all separators"""
    source = "( ) [ ] { } ; , . :"
    expected = "(,),[,],{,},;,,,.,:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_036():
    """Test separators in context"""
    source = "array[index]; method(); {block}"
    expected = "array,[,index,],;,method,(,),;,{,block,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_037():
    """Test special characters (tilde and ampersand)"""
    source = "~ &"
    expected = "~,&,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_038():
    """Test destructor syntax"""
    source = "~Rectangle()"
    expected = "~,Rectangle,(,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_039():
    """Test reference syntax"""
    source = "int & ref"
    expected = "int,&,ref,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_040():
    """Test line comments"""
    source = "x := 5; # this is a comment"
    expected = "x,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_041():
    """Test line comment at end of file"""
    source = "int x; # declare x"
    expected = "int,x,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_042():
    """Test block comments"""
    source = "x := /* comment */ 5;"
    expected = "x,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_043():
    """Test multiline block comments"""
    source = """x := /* this is a 
    multiline comment */ 5;"""
    expected = "x,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_044():
    """Test comment at end of file"""
    source = "x := 5; # comment at end"
    expected = "x,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_045():
    """Test # inside block comment"""
    source = "/* This is a block comment so # has no meaning here */ x := 5;"
    expected = "x,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_046():
    """Test /* inside line comment"""
    source = "x := 5; # This is a line comment so /* has no meaning here"
    expected = "x,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_047():
    """Test nested comments (should not nest)"""
    source = "x := /* outer /* inner */ still outer */ 5;"
    expected = "x,:=,still,outer,*,/,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_048():
    """Test various whitespace characters"""
    source = "x\t:=\n5\r\n;\f"
    expected = "x,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_049():
    """Test tokens separated only by whitespace"""
    source = "   x   :=   5   ;   "
    expected = "x,:=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_050():
    """Test error character"""
    source = "int x := 5; @ invalid"
    expected = "int,x,:=,5,;,Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_051():
    """Test multiple error characters"""
    source = "x @ y # z"
    expected = "x,Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_052():
    """Test Unicode characters as errors"""
    source = "x := 5 + €"
    expected = "x,:=,5,+,Error Token €"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_053():
    """Test complex arithmetic expression"""
    source = "(a + b) * c / d - e % f"
    expected = "(,a,+,b,),*,c,/,d,-,e,%,f,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_054():
    """Test method call expression"""
    source = "obj.method(param1, param2)"
    expected = "obj,.,method,(,param1,,,param2,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_055():
    """Test array access"""
    source = "arr[i + 1] := value"
    expected = "arr,[,i,+,1,],:=,value,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_056():
    """Test object creation"""
    source = "obj := new Rectangle(5.0, 3.0)"
    expected = "obj,:=,new,Rectangle,(,5.0,,,3.0,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_057():
    """Test adjacent operators"""
    source = "x+-*/"
    expected = "x,+,-,*,/,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_058():
    """Test potential operator confusion"""
    source = "= ! != == = ="
    expected = "Error Token ="
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_059():
    """Test dot vs float literal"""
    source = "1.method() vs 1. vs .method"
    expected = "1.,method,(,),vs,1.,vs,.,method,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_060():
    """Test number-identifier separation"""
    source = "123abc 123.abc"
    expected = "123,abc,123.,abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_061():
    """Test class declaration"""
    source = "class Rectangle extends Shape {"
    expected = "class,Rectangle,extends,Shape,{,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_062():
    """Test method declaration"""
    source = "float getArea() { return length * width; }"
    expected = "float,getArea,(,),{,return,length,*,width,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_063():
    """Test for loop"""
    source = "for i := 1 to 10 do { sum := sum + i; }"
    expected = "for,i,:=,1,to,10,do,{,sum,:=,sum,+,i,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_064():
    """Test if statement"""
    source = 'if x > 0 then io.writeStr("positive"); else io.writeStr("negative");'
    expected = "if,x,>,0,then,io,.,writeStr,(,positive,),;,else,io,.,writeStr,(,negative,),;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_065():
    """Test destructor and constructor"""
    source = "Rectangle() { } ~Rectangle() { }"
    expected = "Rectangle,(,),{,},~,Rectangle,(,),{,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_066():
    """Test only whitespace"""
    source = "   \t\n\r\f   "
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_067():
    """Test empty input"""
    source = ""
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_068():
    """Test only comments"""
    source = "/* comment */ # another comment"
    expected = "EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_069():
    """Test string with only escape sequences"""
    source = '"\\n\\t\\r"'
    expected = "\\n\\t\\r,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_070():
    """Test string ending with backslash (should be unclosed string)"""
    source = '"test\\"'
    expected = "Unclosed String: test\\\""
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_071():
    """Test very long string"""
    source = '"' + 'a' * 1000 + '"'
    expected = 'a' * 1000 + ',EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_072():
    """Test very long identifier"""
    source = 'a' * 1000
    expected = 'a' * 1000 + ',EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_073():
    """Test very long number"""
    source = '1' * 999
    expected = '1' * 999 + ',EOF'
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_074():
    """Test multiple consecutive operators"""
    source = "x+++y--*z"
    expected = "x,+,+,+,y,-,-,*,z,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_075():
    """Test complex nested expressions"""
    source = "((a + b) * (c - d) / (e % f)) && !g || h"
    expected = "(,(,a,+,b,),*,(,c,-,d,),/,(,e,%,f,),),&&,!,g,||,h,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_076():
    """Test comment with special characters inside"""
    source = "x := 5; /* comment with @#$%^&*() */ y := 10;"
    expected = "x,:=,5,;,y,:=,10,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_077():
    """Test string with all special characters"""
    source = '"!@$%^&*()_+-=[]{}|;:,.<>/`~"'
    expected = "!@$%^&*()_+-=[]{}|;:,.<>/`~,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_078():
    """Test mixed content"""
    source = 'class Test { int x := 10; string message := "Hello, World!"; void display() { io.writeStr(message); } }'
    expected = "class,Test,{,int,x,:=,10,;,string,message,:=,Hello, World!,;,void,display,(,),{,io,.,writeStr,(,message,),;,},},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_079():
    """Test invalid float literals"""
    source = "12e 34.56.78 9.0e+"
    expected = "12,e,34.56,.,78,9.0,e,+,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_080():
    """Test float literals with leading zeros"""
    source = "0.1 00.5 000.33 0123.456"
    expected = "0.1,00.5,000.33,0123.456,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_081():
    """Test statements with various tokens"""
    source = "if (x >= 10 && y == 20) { return true; } else { return false; }"
    expected = "if,(,x,>=,10,&&,y,==,20,),{,return,true,;,},else,{,return,false,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_082():
    """Test nested method calls and array access"""
    source = "obj.getArray()[index + 1].method(param);"
    expected = "obj,.,getArray,(,),[,index,+,1,],.,method,(,param,),;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_083():
    """Test complex expression with multiple operators"""
    source = "result := (a + b) * (c / d) - e % f ^ g && !h || i;"
    expected = "result,:=,(,a,+,b,),*,(,c,/,d,),-,e,%,f,^,g,&&,!,h,||,i,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected 

def test_084():
    """Test string with all valid escape sequences"""
    source = '"\\b\\f\\r\\n\\t\\"\\""'
    expected = "\\b\\f\\r\\n\\t\\\"\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected 

def test_085():
    """Simple English string"""
    source = '"I love bach khoa"'
    expected = "I love bach khoa,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_086():
    source = '"tôi có thể code 4 mùa, mùa xuân, mùa hạ, mùa thu, mùa đông"'
    expected = "tôi có thể code 4 mùa, mùa xuân, mùa hạ, mùa thu, mùa đông,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_087():
    source = '"tôi có thể code 3 ngày, ngày hôm qua, ngày hôm nay, ngày mai"'
    expected = "tôi có thể code 3 ngày, ngày hôm qua, ngày hôm nay, ngày mai,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_088():
    source = '"This nightmare never ends...'
    expected = 'Unclosed String: This nightmare never ends...'
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_089():
    """String with mixed illegal escapes"""
    source = '"Bad \\q\\y\\z boy"'
    expected = 'Illegal Escape In String: Bad \\q'
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_090(): 
    """Test all keywords"""
    source = "bool break const continue else false float for func if in int let return string true void while"
    expected = "bool,break,const,continue,else,false,float,for,func,if,in,int,let,return,string,true,void,while,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_091():
    """Test identifiers with underscores"""
    source = "_ __ ___ ____"
    expected = "_,__,___,____,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_091b():
    """Test pipeline operator recognition"""
    source = 'data >> process >> output'
    expected = "data,>,>,process,>,>,output,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_092():
    """Test operators with numbers without spaces"""
    source = '5+3-2*1/4%2'
    expected = "5,+,3,-,2,*,1,/,4,%,2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_093():
    """Test tokenization of nested function calls"""
    source = 'f(k(h(a), i(z)), j(e))'
    expected = "f,(,k,(,h,(,a,),,,i,(,z,),),,,j,(,e,),),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_094():
    """Test invalid scientific notation formats"""
    source = '1.23e 4.56e+ 7.89e-'
    expected = "1.23,e,4.56,e,+,7.89,e,-,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_095():
    """Test tokenization of nested blocks"""
    source = '{ { { x := 1; } y := 2; } z := 3; }'
    expected = "{,{,{,x,:=,1,;,},y,:=,2,;,},z,:=,3,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_096():
    """Test tokenization of function with multiple parameters"""
    source = 'func process(a: int, b: float, c: bool, d: string) : void { return; }'
    expected = "func,process,(,a,:,int,,,b,:,float,,,c,:,bool,,,d,:,string,),:,void,{,return,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_097():
    """Test tokenization of function with default parameters"""
    source = 'func process(a: int := 0, b: float := 0.0) : void { return; }'
    expected = "func,process,(,a,:,int,:=,0,,,b,:,float,:=,0.0,),:,void,{,return,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_098():
    """Test complex program with all features"""
    source = """
    const PI: float := 3.14159;
    func area(r: float) : float {
        return PI * r * r;
    }
    func main() : void {
        let radius := 5.0;
        let result := radius >> area >> str;
        print("Area: " + result);
    }
    """
    expected = "const,PI,:,float,:=,3.14159,;,func,area,(,r,:,float,),:,float,{,return,PI,*,r,*,r,;,},func,main,(,),:,void,{,let,radius,:=,5.0,;,let,result,:=,radius,>,>,area,>,>,str,;,print,(,Area: ,+,result,),;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
    
def test_099():
    """Test multiple line comments"""
    """Test multiple line comments"""
    source = """# Comment 1
# Comment 2
let x := 1; # Comment 3"""
    expected = "let,x,:=,1,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected
def test_100():
    """Test tokenization of function call with pipeline operator"""
    source = 'input() >> process >> format(true) >> output()'
    expected = "input,(,),>,>,process,>,>,format,(,true,),>,>,output,(,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_101():
    """Test tokenization of expressions with unary operators"""
    source = '!a && -b || +c'
    expected = "!,a,&&,-,b,||,+,c,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected