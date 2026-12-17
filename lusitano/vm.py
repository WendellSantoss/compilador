"""Máquina virtual de pilha para o bytecode Lusitano."""
from .tokens import ErroCompilacao

class MaquinaVirtual:
    def __init__(self,saida=print): self.saida=saida; self.variaveis={}; self.pilha=[]
    def executar(self,codigo):
        self.variaveis={}; self.pilha=[]
        for ins in codigo:
            op,arg=ins.operacao,ins.argumento
            if op=="FIM": break
            if op=="CONSTANTE": self.pilha.append(arg)
            elif op=="CARREGAR":
                if arg not in self.variaveis: raise ErroCompilacao(f"Variável '{arg}' não encontrada.")
                self.pilha.append(self.variaveis[arg])
            elif op=="ARMAZENAR": self.variaveis[arg]=self._pop()
            elif op=="ESCREVER": self.saida(self._pop())
            elif op=="DESCARTAR": self._pop()
            elif op=="NEGAR": self.pilha.append(-self._pop())
            elif op=="NAO": self.pilha.append(not self._pop())
            else:
                b,a=self._pop(),self._pop(); self.pilha.append(self._binario(op,a,b))
        return self.variaveis
    def _pop(self):
        if not self.pilha: raise ErroCompilacao("Pilha vazia: bytecode inválido.")
        return self.pilha.pop()
    @staticmethod
    def _binario(op,a,b):
        funcoes={"SOMAR":lambda:a+b,"SUBTRAIR":lambda:a-b,"MULTIPLICAR":lambda:a*b,"DIVIDIR":lambda:a/b,"IGUAL":lambda:a==b,"DIFERENTE":lambda:a!=b,"MENOR":lambda:a<b,"MENOR_IGUAL":lambda:a<=b,"MAIOR":lambda:a>b,"MAIOR_IGUAL":lambda:a>=b,"E":lambda:bool(a) and bool(b),"OU":lambda:bool(a) or bool(b)}
        try: return funcoes[op]()
        except ZeroDivisionError as exc: raise ErroCompilacao("Divisão por zero.") from exc
        except (TypeError,KeyError) as exc: raise ErroCompilacao(f"Operação inválida: {op}.") from exc
