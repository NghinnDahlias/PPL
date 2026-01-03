grammar OPLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options{
	language=Python3;
}



// -------- PARSER --------

// BẮT ĐẦU
program: classdecl EOF;

// -----------------------------
// Class declarations
// -----------------------------

classdecl: classdecl CLASS ID exte LB memberlist RB | CLASS ID exte LB memberlist RB;
exte: EXTENDS ID | ; 
memberlist: memberlist attributeDecl | memberlist methodDecl | memberlist consDecl | memberlist desDecl | ;


// Attribute declaration
attributeDecl: optModifiers typenotvoid attrilist SM;
optModifiers: FINAL | STATIC | FINAL STATIC | STATIC FINAL | ;
attrilist: attriname moreAttri;
moreAttri: CM attriname moreAttri | ;
attriname: ID optAssign;
optAssign: ASSIGN expr | ;

// Method declaration
methodDecl: STATIC? type ID LP paramList? RP blockstmt;
paramList: paramList SM param | param;
param: metype paramIds;
paramIds: paramIds CM ID | ID;
metype: INT | FLOAT | BOOLEAN | STRING | arraytype | ID | alltype1 AMPERSTAND;
alltype1: INT | FLOAT | BOOLEAN | STRING | arraytype | ID; 

// Constructor declaration
consDecl: defaultcons | copycons | userdefinedcons;
defaultcons: ID LP RP blockstmt;
copycons: ID LP ID ID RP blockstmt;
userdefinedcons: ID LP paralist RP blockstmt;

paralist: paralistsmall | ;
paralistsmall: paralistsmall SM para | para;
para: type idlist;
idlist: idlist CM ID | ID; 

// Destructor declaration
desDecl: TILDE ID LP RP blockstmt;

// TYPE
type: INT | FLOAT | BOOLEAN | STRING | VOID | arraytype | ID | alltype AMPERSTAND;
typenotvoid: INT | FLOAT | BOOLEAN | STRING | arraytype | ID | alltype AMPERSTAND;
alltype: INT | FLOAT | BOOLEAN | STRING | arraytype | ID; 
arraytype: (INT | FLOAT | BOOLEAN | STRING | ID) LSB INTLIT RSB ; 

// Expression
expr:  expr1 LE expr1 | expr1 GE expr1 | expr1 LT expr1  | expr1 GT expr1 | expr1 ;
expr1:  expr2 NEQ expr2 | expr2 EQ expr2 | expr2 ;
expr2: expr2 OR expr3 | expr2 AND expr3 | expr3 ;
expr3: expr3 ADD expr4 | expr3 SUB expr4 | expr4 ;
expr4: expr4 MUL expr5 | expr4 MOD expr5 | expr4 INTDIV expr5 | expr4 FLOATDIV expr5 | expr5;
expr5: expr5 CONCAT expr6 | expr6;
expr6: NOT expr6 | expr7;
expr7: ADD expr7 | SUB expr7 | expr8 ;
expr8: expr10 memberaccess? arrayaccess? ;
memberaccess: memberaccess DOT ID | memberaccess DOT ID LP exprlist RP | DOT ID | DOT ID LP exprlist RP;
arrayaccess: arrayaccess LSB expr RSB | LSB expr RSB ;



expr10: oc | expr11 ;
expr11: INTLIT | TRUE | FALSE | FLOATLIT | key | STRINGLIT | ID | LP expr RP | arraylit;

key: TRUE | FALSE | NIL | THIS;
oc: NEW ID LP exprlist RP ;
exprlist: exprlistsmall | ;
exprlistsmall: exprlistsmall CM expr | expr ;

// Statement
stmt: blockstmt | assignstmt | ifstmt | forstmt | breakstmt | continuestmt | returnstmt | methodinvostmt;

/// Blockstatement
blockstmt: LB listblockstmt RB ;
listblockstmt: sevardecl stmtlist |  ;
sevardecl: sevardecl FINAL typenotvoid attrilist SM | sevardecl typenotvoid attrilist SM | ;
stmtlist: stmtlist stmt | ;

// Assignment statement
assignstmt: lhs ASSIGN expr SM ;
lhs: (temp4 | THIS) memberaccess? arrayaccess |  (temp4 | THIS) memberaccess? DOT ID | ID;
temp4: INTLIT | FLOATLIT | TRUE | FALSE | STRINGLIT | ID | LP expr RP | NIL | arraylit;

// If statement
ifstmt: IF expr THEN stmt (ELSE stmt)?;

// For statement
forstmt: FOR ID ASSIGN expr TO expr DO stmt | FOR ID ASSIGN expr DOWNTO expr DO stmt;

// Break statement
breakstmt: BREAK SM;

// Continue statement
continuestmt: CONTINUE SM;

// Return statement
returnstmt: RETURN expr SM | RETURN SM ;

// Method Invocation statement
methodinvostmt: expr10 memberaccess? DOT ID LP exprlist RP SM ;

// ---------------- STATEMENTS & DECLARATIONS ----------------
primary: ID | arraylit | literal | THIS | NEW ID LP exprlist RP | LP expr RP;

literal: INTLIT | FLOATLIT | TRUE | FALSE | STRINGLIT | arraylit | NIL;
arraylit:  LB alist RB;
alist: alist CM arrayElement | arrayElement ;
arrayElement: INTLIT | NIL | FLOATLIT | TRUE | FALSE | STRINGLIT;

// -------- LEXICAL STRUCTURE --------

// Keyword
BOOLEAN: 'boolean' ;
BREAK: 'break' ;
CLASS: 'class' ;
CONTINUE: 'continue' ;
DO: 'do' ;
ELSE: 'else' ;
EXTENDS: 'extends' ;
FLOAT: 'float' ;
IF: 'if' ;
INT: 'int' ;
NEW: 'new' ;
STRING: 'string' ; 
THEN: 'then' ;
FOR: 'for' ;
RETURN: 'return' ; 
TRUE: 'true' ;
FALSE: 'false' ;
VOID: 'void' ;
NIL: 'nil' ;
THIS: 'this' ;
FINAL: 'final' ;
STATIC: 'static' ;
TO: 'to' ;
DOWNTO: 'downto' ;

// Operator
ADD: '+' ;
SUB: '-' ;
MUL: '*' ;
FLOATDIV: '/' ;
INTDIV: '\\' ;
MOD: '%' ;
NEQ: '!=' ;
EQ: '==' ;
LT: '<' ;
GT: '>' ;
LE: '<=';
GE: '>=';
OR: '||' ;
AND: '&&' ;
NOT: '!' ;
CONCAT: '^';
ASSIGN: ':=';      

// Separator
LSB: '[' ;
RSB: ']' ;
LB: '{' ;
RB: '}' ;
LP: '(' ;
RP: ')' ;
SM: ';';
CL: ':';
DOT: '.';
CM: ',';

// Special Characters
TILDE: '~';
AMPERSTAND: '&';

BOOLEANLIT: TRUE | FALSE;

// Identifier
ID: [a-zA-Z_][a-zA-Z0-9_]*;

// Integer literal
INTLIT: [0-9]+ ;

// Float Literal
fragment DI: [0-9];
fragment EXPO: [eE] [+-]? DI+ ;
fragment DECI: '.' DI* EXPO? ; 
FLOATLIT: DI+ DECI | DI+ EXPO;

// Boolean Literal

// String Literals
fragment ES: '\\b' | '\\f' | '\\r' | '\\n' | '\\t' | '\\"' | '\\\\' ;
STRINGLIT: '"' (ES | ~[\\\r\n])*? '"' {self.text = self.text[1:-1]} ;
UNCLOSE_STRING: '"' (ES | ~["\\\r\n])* [\r\n]*  {self.text = self.text[1:]};
ILLEGAL_ESCAPE: '"' (ES | ~["\\\r\n])* '\\' ~[bfrnt"\\] {self.text = self.text[1:]} ;

// Comments
LINECMT: '#' ~[\r\n]* -> skip;
BLOCKCMT: '/*' ( . | '\r' | '\n' )*? '*/' -> skip ;

// Whitespace characters
WS: [ \t\f\r\n]+ -> skip;

ERROR_CHAR: .;
