grammar expr;

root: expr EOF;

expr: expr MAS expr|NUM;

NUM: [0-9]+;
MAS:'+';
WS: [\t\r\n]+ -> skip;
IF:'if';
DOTDOBLE:':';