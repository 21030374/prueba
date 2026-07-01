from antlr4 import *
from ExprLexer import exprLexer
import sys

input_stream = FileStream(sys.argv[1]) 
# lexer = exprLexer(InputStream(input("?")))
lexer = exprLexer(input_stream)

tokens = CommonTokenStream(lexer)
tokens.fill()

print(tokens)

for token in tokens.tokens:
    print("Texto: ", token.text)
    print("Tipo: ", token.type)
    print("Linea: ", token.line)
    print("Columna: ", token.column)
    nombre = lexer.symbolicNames[token.type]
    print("Nombre: ", nombre)
    print("===============================")