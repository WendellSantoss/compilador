from . import ast
from .tokens import ErroSemantico
class AnalisadorSemantico:
 def analisar(self,comandos):
  self.funcoes={c.nome:len(c.parametros) for c in comandos if isinstance(c,ast.Funcao)}
  if len(self.funcoes)!=sum(isinstance(c,ast.Funcao) for c in comandos): raise ErroSemantico("Nome de função duplicado.")
  self.escopos=[set()]; self.em_funcao=False; self._comandos(comandos); return True
 def _comandos(self,comandos):
  for c in comandos:
   if isinstance(c,ast.Funcao):
    if c.nome in self.escopos[0]: raise ErroSemantico(f"Nome {c.nome!r} já declarado.")
    antigo=self.escopos; estado=self.em_funcao; self.escopos=[set(),set(c.parametros)]; self.em_funcao=True
    if len(set(c.parametros))!=len(c.parametros): raise ErroSemantico(f"Parâmetros duplicados em {c.nome}.")
    self._comandos(c.corpo.comandos); self.escopos=antigo; self.em_funcao=estado; self.escopos[0].add(c.nome)
   elif isinstance(c,ast.Retorno):
    if not self.em_funcao: raise ErroSemantico("retorne só pode ser usado dentro de uma função.")
    if c.valor is not None: self._expr(c.valor)
   elif isinstance(c,ast.Declaracao):
    if self._declarada(c.nome): raise ErroSemantico(f"Variável {c.nome!r} já declarada em escopo visível.")
    if c.inicializador is not None: self._expr(c.inicializador)
    self.escopos[-1].add(c.nome)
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
  if isinstance(e,ast.Chamada):
   if e.nome not in self.funcoes: raise ErroSemantico(f"Função {e.nome!r} não declarada.")
   if len(e.argumentos)!=self.funcoes[e.nome]: raise ErroSemantico(f"Função {e.nome!r} espera {self.funcoes[e.nome]} argumento(s), recebeu {len(e.argumentos)}.")
   for a in e.argumentos: self._expr(a)
  elif isinstance(e,ast.Binaria): self._expr(e.esquerda); self._expr(e.direita)
  elif isinstance(e,ast.Unaria): self._expr(e.direita)
  elif isinstance(e,ast.Agrupamento): self._expr(e.expressao)
