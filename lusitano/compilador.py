"""Orquestra as etapas do processo de compilação."""

from .bytecode import GeradorBytecode
from .lexer import Lexer
from .otimizador import Otimizador
from .parser import Parser
from .semantica import AnalisadorSemantico


class Compilador:
    """Coordena análise léxica, sintática, semântica e geração de código."""

    def compilar(self, fonte, otimizar=False):
        tokens = Lexer(fonte).analisar()
        arvore = Parser(tokens).analisar()

        if otimizar:
            arvore = Otimizador().otimizar(arvore)

        AnalisadorSemantico().analisar(arvore)
        codigo = GeradorBytecode().gerar(arvore)

        return tokens, arvore, codigo
