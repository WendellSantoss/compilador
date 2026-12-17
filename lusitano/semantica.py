"""Verificações semânticas iniciais sobre declarações e identificadores."""
from . import ast
from .tokens import ErroSemantico

class AnalisadorSemantico:
    def analisar(self,comandos):
        declaradas=set()
        for c in comandos:
            if isinstance(c,ast.Declaracao):
                if c.nome in declaradas: raise ErroSemantico(f"Variável '{c.nome}' já foi declarada.")
                if c.inicializador is not None: self._expr(c.inicializador,declaradas)
                declaradas.add(c.nome)
            elif isinstance(c,ast.Atribuicao):
                if c.nome not in declaradas: raise ErroSemantico(f"Variável '{c.nome}' não foi declarada.")
                self._expr(c.valor,declaradas)
            elif isinstance(c,ast.Escrita): self._expr(c.expressao,declaradas)
            elif isinstance(c,ast.ExpressaoStmt): self._expr(c.expressao,declaradas)
        return True
    def _expr(self,e,nomes):
        if isinstance(e,ast.Variavel) and e.nome not in nomes: raise ErroSemantico(f"Variável '{e.nome}' não foi declarada.")
        if isinstance(e,ast.Binaria): self._expr(e.esquerda,nomes); self._expr(e.direita,nomes)
        elif isinstance(e,ast.Unaria): self._expr(e.direita,nomes)
        elif isinstance(e,ast.Agrupamento): self._expr(e.expressao,nomes)
