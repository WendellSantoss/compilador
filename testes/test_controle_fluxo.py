import unittest
from lusitano.compilador import Compilador
from lusitano.vm import MaquinaVirtual
from lusitano.tokens import ErroSemantico,ErroExecucao
class TesteFluxo(unittest.TestCase):
 def executar(self,s,**kw):
  out=[]; _,_,bc=Compilador().compilar(s,**kw); MaquinaVirtual(saida=out.append).executar(bc); return out
 def test_se(self): self.assertEqual(self.executar("se (verdadeiro) { escreva(1); }"),[1])
 def test_senao(self): self.assertEqual(self.executar("se (falso) { escreva(1); } senao { escreva(2); }"),[2])
 def test_enquanto(self): self.assertEqual(self.executar("variavel i=0; enquanto(i<4){ escreva(i); i=i+1; }"),[0,1,2,3])
 def test_escopo(self):
  with self.assertRaises(ErroSemantico): Compilador().compilar("{ variavel x=1; } escreva(x);")
 def test_otimizacao(self): self.assertEqual(self.executar("escreva(2+3*4);",otimizar=True),[14])
 def test_limite(self):
  _,_,bc=Compilador().compilar("enquanto(verdadeiro){ escreva(1); }")
  with self.assertRaises(ErroExecucao): MaquinaVirtual(saida=lambda x:None,limite_instrucoes=15).executar(bc)
if __name__=="__main__": unittest.main()
