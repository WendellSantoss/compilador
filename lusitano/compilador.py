"""Orquestra o pipeline de compilação."""
from .lexer import Lexer
from .parser import Parser
from .semantica import AnalisadorSemantico
from .bytecode import GeradorBytecode

class Compilador:
    def compilar(self,fonte):
        tokens=Lexer(fonte).analisar(); arvore=Parser(tokens).analisar()
        AnalisadorSemantico().analisar(arvore); codigo=GeradorBytecode().gerar(arvore)
        return tokens,arvore,codigo
