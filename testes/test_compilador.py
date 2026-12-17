import unittest
from lusitano.compilador import Compilador
from lusitano.vm import MaquinaVirtual
from lusitano.tokens import ErroSemantico

class TesteCompilador(unittest.TestCase):
    def executar(self,fonte):
        saidas=[]; _,_,codigo=Compilador().compilar(fonte); MaquinaVirtual(saida=saidas.append).executar(codigo); return saidas
    def test_calculo(self): self.assertEqual(self.executar("variavel x = 4 + 3 * 2; escreva(x);"),[10])
    def test_concatenacao(self): self.assertEqual(self.executar('escreva("Olá " + "mundo");'),["Olá mundo"])
    def test_comparacao(self): self.assertEqual(self.executar("escreva(5 > 2);"),[True])
    def test_variavel_inexistente(self):
        with self.assertRaises(ErroSemantico): Compilador().compilar("escreva(nao_existe);")

if __name__=="__main__": unittest.main()
