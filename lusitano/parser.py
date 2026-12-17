from . import ast
from .tokens import ErroSintatico, TipoToken as T
class Parser:
 def __init__(self,tokens): self.tokens=tokens; self.i=0
 def analisar(self):
  comandos=[]
  while not self._ver(T.FIM): comandos.append(self._declaracao())
  return comandos
 def _declaracao(self):
  if self._aceitar(T.FUNCAO):
   nome=self._consumir(T.IDENTIFICADOR,"Esperado nome da função.").lexema; self._consumir(T.PARENTESE_ESQ,"Esperado ( após nome.")
   params=[]
   if not self._ver(T.PARENTESE_DIR):
    while True:
     params.append(self._consumir(T.IDENTIFICADOR,"Esperado parâmetro.").lexema)
     if not self._aceitar(T.VIRGULA): break
   self._consumir(T.PARENTESE_DIR,"Esperado )."); corpo=self._declaracao()
   if not isinstance(corpo,ast.Bloco): raise ErroSintatico("O corpo da função deve ser um bloco.")
   return ast.Funcao(nome,params,corpo)
  if self._aceitar(T.RETORNE):
   valor=None if self._ver(T.PONTO_VIRGULA) else self._expressao()
   self._consumir(T.PONTO_VIRGULA,"Esperado ; após retorno."); return ast.Retorno(valor)
  if self._aceitar(T.VARIAVEL):
   nome=self._consumir(T.IDENTIFICADOR,"Esperado nome da variável.").lexema
   valor=self._expressao() if self._aceitar(T.IGUAL) else None
   self._consumir(T.PONTO_VIRGULA,"Esperado ; após declaração."); return ast.Declaracao(nome,valor)
  if self._aceitar(T.ESCREVA):
   self._consumir(T.PARENTESE_ESQ,"Esperado (."); valor=self._expressao()
   self._consumir(T.PARENTESE_DIR,"Esperado )."); self._consumir(T.PONTO_VIRGULA,"Esperado ;."); return ast.Escrita(valor)
  if self._aceitar(T.SE):
   self._consumir(T.PARENTESE_ESQ,"Esperado ( após se."); cond=self._expressao(); self._consumir(T.PARENTESE_DIR,"Esperado ).")
   a=self._declaracao(); b=self._declaracao() if self._aceitar(T.SENAO) else None; return ast.Condicional(cond,a,b)
  if self._aceitar(T.ENQUANTO):
   self._consumir(T.PARENTESE_ESQ,"Esperado ( após enquanto."); cond=self._expressao(); self._consumir(T.PARENTESE_DIR,"Esperado )."); return ast.Enquanto(cond,self._declaracao())
  if self._aceitar(T.CHAVE_ESQ):
   itens=[]
   while not self._ver(T.CHAVE_DIR) and not self._ver(T.FIM): itens.append(self._declaracao())
   self._consumir(T.CHAVE_DIR,"Esperado } para fechar bloco."); return ast.Bloco(itens)
  if self._ver(T.IDENTIFICADOR) and self._proximo().tipo==T.IGUAL:
   nome=self._avancar().lexema; self._avancar(); valor=self._expressao(); self._consumir(T.PONTO_VIRGULA,"Esperado ; após atribuição."); return ast.Atribuicao(nome,valor)
  valor=self._expressao(); self._consumir(T.PONTO_VIRGULA,"Esperado ; após expressão."); return ast.ExpressaoStmt(valor)
 def _expressao(self): return self._ou()
 def _ou(self):
  e=self._e()
  while self._aceitar(T.OU): e=ast.Binaria(e,"ou",self._e())
  return e
 def _e(self):
  e=self._igualdade()
  while self._aceitar(T.E): e=ast.Binaria(e,"e",self._igualdade())
  return e
 def _igualdade(self):
  e=self._comparacao()
  while self._aceitar(T.IGUAL_IGUAL,T.DIFERENTE): op=self._anterior().lexema; e=ast.Binaria(e,op,self._comparacao())
  return e
 def _comparacao(self):
  e=self._termo()
  while self._aceitar(T.MAIOR,T.MAIOR_IGUAL,T.MENOR,T.MENOR_IGUAL): op=self._anterior().lexema; e=ast.Binaria(e,op,self._termo())
  return e
 def _termo(self):
  e=self._fator()
  while self._aceitar(T.MAIS,T.MENOS): op=self._anterior().lexema; e=ast.Binaria(e,op,self._fator())
  return e
 def _fator(self):
  e=self._unaria()
  while self._aceitar(T.ASTERISCO,T.BARRA): op=self._anterior().lexema; e=ast.Binaria(e,op,self._unaria())
  return e
 def _unaria(self):
  if self._aceitar(T.MENOS,T.NAO): return ast.Unaria(self._anterior().lexema,self._unaria())
  return self._primaria()
 def _primaria(self):
  if self._aceitar(T.FALSO): return ast.Literal(False)
  if self._aceitar(T.VERDADEIRO): return ast.Literal(True)
  if self._aceitar(T.NULO): return ast.Literal(None)
  if self._aceitar(T.NUMERO,T.TEXTO): return ast.Literal(self._anterior().literal)
  if self._aceitar(T.IDENTIFICADOR):
   nome=self._anterior().lexema
   if self._aceitar(T.PARENTESE_ESQ):
    args=[]
    if not self._ver(T.PARENTESE_DIR):
     while True:
      args.append(self._expressao())
      if not self._aceitar(T.VIRGULA): break
    self._consumir(T.PARENTESE_DIR,"Esperado ) após argumentos."); return ast.Chamada(nome,args)
   return ast.Variavel(nome)
  if self._aceitar(T.PARENTESE_ESQ):
   e=self._expressao(); self._consumir(T.PARENTESE_DIR,"Esperado )."); return ast.Agrupamento(e)
  t=self._atual(); raise ErroSintatico(f"Expressão inválida na linha {t.linha}, coluna {t.coluna}: {t.lexema!r}.")
 def _aceitar(self,*tipos):
  for t in tipos:
   if self._ver(t): self._avancar(); return True
  return False
 def _consumir(self,t,msg):
  if self._ver(t): return self._avancar()
  x=self._atual(); raise ErroSintatico(f"{msg} Linha {x.linha}, coluna {x.coluna}.")
 def _ver(self,t): return self._atual().tipo==t
 def _avancar(self):
  if not self._ver(T.FIM): self.i+=1
  return self._anterior()
 def _atual(self): return self.tokens[self.i]
 def _anterior(self): return self.tokens[self.i-1]
 def _proximo(self): return self.tokens[min(self.i+1,len(self.tokens)-1)]
