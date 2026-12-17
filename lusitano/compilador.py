from .lexer import Lexer
from .parser import Parser
from .semantica import AnalisadorSemantico
from .bytecode import GeradorBytecode
from .otimizador import Otimizador
class Compilador:
 def compilar(self,fonte,otimizar=False):
  tokens=Lexer(fonte).analisar(); arvore=Parser(tokens).analisar()
  if otimizar: arvore=Otimizador().otimizar(arvore)
  AnalisadorSemantico().analisar(arvore)
  return tokens,arvore,GeradorBytecode().gerar(arvore)
