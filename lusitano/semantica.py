from . import ast
from .tokens import ErroSemantico
class AnalisadorSemantico:
 def analisar(self,comandos): self.escopos=[set()]; self._comandos(comandos); return True
 def _comandos(self,comandos):
  for c in comandos:
   if isinstance(c,ast.Declaracao):
    atual=self.escopos[-1]
    if c.nome in atual: raise ErroSemantico(f"Variável {c.nome!r} já declarada neste escopo.")
    if c.inicializador is not None: self._expr(c.inicializador)
    atual.add(c.nome)
   elif isinstance(c,ast.Atribuicao):
    if not self._declarada(c.nome): raise ErroSemantico(f"Variável {c.nome!r} não declarada.")
    self._expr(c.valor)
   elif isinstance(c,ast.Escrita): self._expr(c.expressao)
   elif isinstance(c,ast.ExpressaoStmt): self._expr(c.expressao)
   elif isinstance(c,ast.Bloco):
    self.escopos.append(set()); self._comandos(c.comandos); self.escopos.pop()
   elif isinstance(c,ast.Condicional):
    self._expr(c.condicao); self._comandos([c.entao])
    if c.senao is not None: self._comandos([c.senao])
   elif isinstance(c,ast.Enquanto): self._expr(c.condicao); self._comandos([c.corpo])
 def _declarada(self,n): return any(n in s for s in reversed(self.escopos))
 def _expr(self,e):
  if isinstance(e,ast.Variavel) and not self._declarada(e.nome): raise ErroSemantico(f"Variável {e.nome!r} não declarada.")
  if isinstance(e,ast.Binaria): self._expr(e.esquerda); self._expr(e.direita)
  elif isinstance(e,ast.Unaria): self._expr(e.direita)
  elif isinstance(e,ast.Agrupamento): self._expr(e.expressao)
