import unittest
from lusitano.compilador import Compilador
from lusitano.vm import MaquinaVirtual
from lusitano.tokens import ErroSemantico
class TesteFuncoes(unittest.TestCase):
 def executar(self,fonte):
  saida=[]; _,_,bc=Compilador().compilar(fonte); MaquinaVirtual(saida=saida.append).executar(bc); return saida
 def test_funcao_retorno(self):
  self.assertEqual(self.executar("funcao soma(a,b){ retorne a+b; } escreva(soma(4,5));"),[9])
 def test_recursao(self):
  fonte="funcao fatorial(n){ se(n<=1){ retorne 1; } retorne n*fatorial(n-1); } escreva(fatorial(5));"
  self.assertEqual(self.executar(fonte),[120])
 def test_quantidade_argumentos(self):
  with self.assertRaises(ErroSemantico): Compilador().compilar("funcao soma(a,b){ retorne a+b; } escreva(soma(1));")
 def test_retorno_fora(self):
  with self.assertRaises(ErroSemantico): Compilador().compilar("retorne 2;")
if __name__=="__main__": unittest.main()
