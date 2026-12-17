from .tokens import ErroLexico, TipoToken as T, Token
class Lexer:
 PALAVRAS={"variavel":T.VARIAVEL,"escreva":T.ESCREVA,"verdadeiro":T.VERDADEIRO,"falso":T.FALSO,"nulo":T.NULO,"e":T.E,"ou":T.OU,"nao":T.NAO,"se":T.SE,"senao":T.SENAO,"enquanto":T.ENQUANTO,"funcao":T.FUNCAO,"retorne":T.RETORNE}
 SIMPLES={"+":T.MAIS,"-":T.MENOS,"*":T.ASTERISCO,"/":T.BARRA,"(":T.PARENTESE_ESQ,")":T.PARENTESE_DIR,"{":T.CHAVE_ESQ,"}":T.CHAVE_DIR,";":T.PONTO_VIRGULA,",":T.VIRGULA}
 def __init__(self,fonte): self.fonte=fonte; self.i=0; self.linha=1; self.coluna=1; self.tokens=[]
 def analisar(self):
  while self.i<len(self.fonte):
   self.inicio=self.i; self.col_inicio=self.coluna; c=self._avancar()
   if c in " \r\t": continue
   if c=="\n": self.linha+=1; self.coluna=1; continue
   if c=="#":
    while self._espiar() not in ("\n","\0"): self._avancar()
    continue
   if c in self.SIMPLES: self._adicionar(self.SIMPLES[c]); continue
   pares={"=":(T.IGUAL,T.IGUAL_IGUAL),"!":(None,T.DIFERENTE),"<":(T.MENOR,T.MENOR_IGUAL),">":(T.MAIOR,T.MAIOR_IGUAL)}
   if c in pares:
    simples,duplo=pares[c]
    if self._espiar()=="=": self._avancar(); self._adicionar(duplo)
    elif simples: self._adicionar(simples)
    else: self._erro("Operador ! exige =.")
    continue
   if c=='"': self._texto(); continue
   if c.isdigit(): self._numero(); continue
   if c.isalpha() or c=="_": self._identificador(); continue
   self._erro(f"Caractere inesperado {c!r}.")
  self.tokens.append(Token(T.FIM,"",None,self.linha,self.coluna)); return self.tokens
 def _avancar(self): c=self.fonte[self.i]; self.i+=1; self.coluna+=1; return c
 def _espiar(self): return self.fonte[self.i] if self.i<len(self.fonte) else "\0"
 def _adicionar(self,t,l=None): self.tokens.append(Token(t,self.fonte[self.inicio:self.i],l,self.linha,self.col_inicio))
 def _erro(self,m): raise ErroLexico(f"{m} Linha {self.linha}, coluna {self.col_inicio}.")
 def _texto(self):
  chars=[]
  while self._espiar() not in ('"',"\0"):
   c=self._avancar()
   if c=="\\":
    if self._espiar()=="\0": self._erro("Escape incompleto.")
    e=self._avancar(); mapa={"n":"\n","t":"\t",'"':'"',"\\":"\\"}
    if e not in mapa: self._erro(f"Escape inválido: {e}.")
    chars.append(mapa[e])
   else:
    if c=="\n": self.linha+=1; self.coluna=1
    chars.append(c)
  if self._espiar()=="\0": self._erro("Texto não terminado.")
  self._avancar(); self._adicionar(T.TEXTO,"".join(chars))
 def _numero(self):
  while self._espiar().isdigit(): self._avancar()
  if self._espiar()=="." and self.i+1<len(self.fonte) and self.fonte[self.i+1].isdigit():
   self._avancar()
   while self._espiar().isdigit(): self._avancar()
  s=self.fonte[self.inicio:self.i]; self._adicionar(T.NUMERO,float(s) if "." in s else int(s))
 def _identificador(self):
  while self._espiar().isalnum() or self._espiar()=="_": self._avancar()
  s=self.fonte[self.inicio:self.i]; t=self.PALAVRAS.get(s,T.IDENTIFICADOR); v=True if t==T.VERDADEIRO else False if t==T.FALSO else None; self._adicionar(t,v)
