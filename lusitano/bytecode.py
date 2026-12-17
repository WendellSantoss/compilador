"""Gerador de bytecode para uma máquina virtual baseada em pilha."""
from dataclasses import dataclass
from . import ast

@dataclass(frozen=True)
class Instrucao:
    operacao: str
    argumento: object=None
    def __str__(self): return self.operacao if self.argumento is None else f"{self.operacao} {self.argumento!r}"

class GeradorBytecode:
    OPERADORES={"+":"SOMAR","-":"SUBTRAIR","*":"MULTIPLICAR","/":"DIVIDIR","==":"IGUAL","!=":"DIFERENTE","<":"MENOR","<=":"MENOR_IGUAL",">":"MAIOR",">=":"MAIOR_IGUAL","e":"E","ou":"OU"}
    def gerar(self,comandos):
        self.codigo=[]
        for c in comandos: self._comando(c)
        self._emitir("FIM"); return self.codigo
    def _emitir(self,op,arg=None): self.codigo.append(Instrucao(op,arg))
    def _comando(self,c):
        if isinstance(c,ast.Declaracao):
            self._expr(c.inicializador) if c.inicializador is not None else self._emitir("CONSTANTE",None)
            self._emitir("ARMAZENAR",c.nome)
        elif isinstance(c,ast.Atribuicao): self._expr(c.valor); self._emitir("ARMAZENAR",c.nome)
        elif isinstance(c,ast.Escrita): self._expr(c.expressao); self._emitir("ESCREVER")
        elif isinstance(c,ast.ExpressaoStmt): self._expr(c.expressao); self._emitir("DESCARTAR")
    def _expr(self,e):
        if isinstance(e,ast.Literal): self._emitir("CONSTANTE",e.valor)
        elif isinstance(e,ast.Variavel): self._emitir("CARREGAR",e.nome)
        elif isinstance(e,ast.Agrupamento): self._expr(e.expressao)
        elif isinstance(e,ast.Unaria): self._expr(e.direita); self._emitir("NEGAR" if e.operador=="-" else "NAO")
        elif isinstance(e,ast.Binaria): self._expr(e.esquerda); self._expr(e.direita); self._emitir(self.OPERADORES[e.operador])
