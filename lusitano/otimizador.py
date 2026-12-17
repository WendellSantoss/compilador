from . import ast
class Otimizador:
 def otimizar(self,cs): return [self._cmd(c) for c in cs]
 def _cmd(self,c):
  if isinstance(c,ast.Declaracao): return ast.Declaracao(c.nome,self._expr(c.inicializador) if c.inicializador else None)
  if isinstance(c,ast.Atribuicao): return ast.Atribuicao(c.nome,self._expr(c.valor))
  if isinstance(c,ast.Escrita): return ast.Escrita(self._expr(c.expressao))
  if isinstance(c,ast.ExpressaoStmt): return ast.ExpressaoStmt(self._expr(c.expressao))
  if isinstance(c,ast.Bloco): return ast.Bloco(self.otimizar(c.comandos))
  if isinstance(c,ast.Funcao): return ast.Funcao(c.nome,c.parametros,self._cmd(c.corpo))
  if isinstance(c,ast.Retorno): return ast.Retorno(self._expr(c.valor) if c.valor else None)
  if isinstance(c,ast.Condicional):
   cond=self._expr(c.condicao); a=self._cmd(c.entao); b=self._cmd(c.senao) if c.senao else None
   if isinstance(cond,ast.Literal): return a if bool(cond.valor) else (b or ast.Bloco([]))
   return ast.Condicional(cond,a,b)
  if isinstance(c,ast.Enquanto): return ast.Enquanto(self._expr(c.condicao),self._cmd(c.corpo))
  return c
 def _expr(self,e):
  if e is None: return None
  if isinstance(e,ast.Chamada): return ast.Chamada(e.nome,[self._expr(a) for a in e.argumentos])
  if isinstance(e,ast.Agrupamento): return self._expr(e.expressao)
  if isinstance(e,ast.Unaria):
   d=self._expr(e.direita)
   if isinstance(d,ast.Literal):
    try: return ast.Literal(-d.valor if e.operador=="-" else not d.valor)
    except TypeError: pass
   return ast.Unaria(e.operador,d)
  if isinstance(e,ast.Binaria):
   a=self._expr(e.esquerda); b=self._expr(e.direita)
   if isinstance(a,ast.Literal) and isinstance(b,ast.Literal):
    f={"+":lambda:a.valor+b.valor,"-":lambda:a.valor-b.valor,"*":lambda:a.valor*b.valor,"/":lambda:a.valor/b.valor,"==":lambda:a.valor==b.valor,"!=":lambda:a.valor!=b.valor,"<":lambda:a.valor<b.valor,"<=":lambda:a.valor<=b.valor,">":lambda:a.valor>b.valor,">=":lambda:a.valor>=b.valor,"e":lambda:bool(a.valor) and bool(b.valor),"ou":lambda:bool(a.valor) or bool(b.valor)}
    try:
     if e.operador=="/" and b.valor==0: return ast.Binaria(a,e.operador,b)
     return ast.Literal(f[e.operador]())
    except (TypeError,ValueError,KeyError,ZeroDivisionError): pass
   return ast.Binaria(a,e.operador,b)
  return e
