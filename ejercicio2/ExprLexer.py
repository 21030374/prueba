# Generated from ./expr.g4 by ANTLR 4.13.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


def serializedATN():
    return [
        4,0,5,30,6,-1,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,1,0,4,0,13,
        8,0,11,0,12,0,14,1,1,1,1,1,2,4,2,20,8,2,11,2,12,2,21,1,2,1,2,1,3,
        1,3,1,3,1,4,1,4,0,0,5,1,1,3,2,5,3,7,4,9,5,1,0,2,1,0,48,57,2,0,9,
        10,13,13,31,0,1,1,0,0,0,0,3,1,0,0,0,0,5,1,0,0,0,0,7,1,0,0,0,0,9,
        1,0,0,0,1,12,1,0,0,0,3,16,1,0,0,0,5,19,1,0,0,0,7,25,1,0,0,0,9,28,
        1,0,0,0,11,13,7,0,0,0,12,11,1,0,0,0,13,14,1,0,0,0,14,12,1,0,0,0,
        14,15,1,0,0,0,15,2,1,0,0,0,16,17,5,43,0,0,17,4,1,0,0,0,18,20,7,1,
        0,0,19,18,1,0,0,0,20,21,1,0,0,0,21,19,1,0,0,0,21,22,1,0,0,0,22,23,
        1,0,0,0,23,24,6,2,0,0,24,6,1,0,0,0,25,26,5,105,0,0,26,27,5,102,0,
        0,27,8,1,0,0,0,28,29,5,58,0,0,29,10,1,0,0,0,3,0,14,21,1,6,0,0
    ]

class exprLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    NUM = 1
    MAS = 2
    WS = 3
    IF = 4
    DOTDOBLE = 5

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'+'", "'if'", "':'" ]

    symbolicNames = [ "<INVALID>",
            "NUM", "MAS", "WS", "IF", "DOTDOBLE" ]

    ruleNames = [ "NUM", "MAS", "WS", "IF", "DOTDOBLE" ]

    grammarFileName = "expr.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


