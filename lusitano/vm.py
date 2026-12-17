from .tokens import ErroExecucao
class MaquinaVirtual:
 def __init__(self,saida=print,limite_instrucoes=1000000,rastrear=False):
  self.saida=saida; self.limite=limite_instrucoes; self.rastrear=rastrear; self.variaveis={}; self.pilha=[]
 def executar(self,codigo):
  self.variaveis={}; self.pilha=[]; self.funcoes={}; self.frames=[]; self.ambiente=self.variaveis
  for i,ins in enumerate(codigo):
   if ins.operacao=="DEFINIR_FUNCAO":
    nome,params,inicio=ins.argumento; self.funcoes[nome]=(params,inicio)
  passos=0; pc=0
  while pc<len(codigo):
   ins=codigo[pc]; op,arg=ins.operacao,ins.argumento; passos+=1
   if passos>self.limite: raise ErroExecucao(f"Limite de {self.limite} instruções excedido.")
   if self.rastrear: self.saida(f"[{pc:04d}] {ins} | pilha={self.pilha!r}")
   if op=="FIM": break
   if op=="DEFINIR_FUNCAO": pc+=1; continue
   if op=="CONSTANTE": self.pilha.append(arg)
   elif op=="CARREGAR":
    if arg in self.ambiente: self.pilha.append(self.ambiente[arg])
    elif arg in self.variaveis: self.pilha.append(self.variaveis[arg])
    else: raise ErroExecucao(f"Variável {arg!r} não inicializada.")
   elif op=="ARMAZENAR":
    if self.frames: self.ambiente[arg]=self._pop()
    else: self.variaveis[arg]=self._pop()
   elif op=="ESCREVER": self.saida(self._pop())
   elif op=="DESCARTAR": self._pop()
   elif op=="NEGAR": self.pilha.append(-self._pop())
   elif op=="NAO": self.pilha.append(not self._pop())
   elif op=="SALTO": pc=self._destino(arg); continue
   elif op=="SALTO_SE_FALSO":
    if not self._pop(): pc=self._destino(arg); continue
   elif op=="CHAMAR":
    nome,qtd=arg
    if nome not in self.funcoes: raise ErroExecucao(f"Função {nome!r} não encontrada.")
    params,inicio=self.funcoes[nome]
    if qtd!=len(params): raise ErroExecucao(f"Quantidade inválida de argumentos para {nome}.")
    args=[self._pop() for _ in range(qtd)][::-1]
    self.frames.append((pc+1,self.ambiente,len(self.pilha)))
    self.ambiente=dict(zip(params,args)); pc=inicio+1; continue
   elif op=="RETORNAR":
    valor=self._pop()
    if not self.frames: raise ErroExecucao("Retorno sem chamada ativa.")
    retorno,anterior,base=self.frames.pop(); self.ambiente=anterior
    self.pilha=self.pilha[:base]; self.pilha.append(valor); pc=retorno; continue
   else:
    b,a=self._pop(),self._pop(); self.pilha.append(self._binario(op,a,b))
   pc+=1
  return self.variaveis
 def _destino(self,a):
  if not isinstance(a,int) or a<0: raise ErroExecucao(f"Salto inválido: {a!r}.")
  return a
 def _pop(self):
  if not self.pilha: raise ErroExecucao("Pilha vazia: bytecode inválido.")
  return self.pilha.pop()
 @staticmethod
 def _binario(op,a,b):
  fs={"SOMAR":lambda:a+b,"SUBTRAIR":lambda:a-b,"MULTIPLICAR":lambda:a*b,"DIVIDIR":lambda:a/b,"IGUAL":lambda:a==b,"DIFERENTE":lambda:a!=b,"MENOR":lambda:a<b,"MENOR_IGUAL":lambda:a<=b,"MAIOR":lambda:a>b,"MAIOR_IGUAL":lambda:a>=b,"E":lambda:bool(a) and bool(b),"OU":lambda:bool(a) or bool(b)}
  try:
   if op not in fs: raise ErroExecucao(f"Instrução desconhecida: {op}.")
   return fs[op]()
  except ZeroDivisionError as e: raise ErroExecucao("Divisão por zero.") from e
  except TypeError as e: raise ErroExecucao(f"Tipos incompatíveis em {op}.") from e
