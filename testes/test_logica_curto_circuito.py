import unittest

from lusitano.compilador import Compilador
from lusitano.vm import MaquinaVirtual


class TesteLogicaCurtoCircuito(unittest.TestCase):
    def executar(self, fonte):
        saidas = []
        _, _, codigo = Compilador().compilar(fonte)
        MaquinaVirtual(saida=saidas.append).executar(codigo)
        return saidas

    def test_falso_e_nao_avalia_segundo_operando(self):
        fonte = """
        funcao efeito() {
            escreva("nao deveria executar");
            retorne verdadeiro;
        }
        escreva(falso e efeito());
        """
        self.assertEqual(self.executar(fonte), [False])

    def test_verdadeiro_ou_nao_avalia_segundo_operando(self):
        fonte = """
        funcao efeito() {
            escreva("nao deveria executar");
            retorne falso;
        }
        escreva(verdadeiro ou efeito());
        """
        self.assertEqual(self.executar(fonte), [True])

    def test_e_avalia_segundo_operando_quando_necessario(self):
        fonte = """
        funcao efeito() {
            escreva("executou");
            retorne verdadeiro;
        }
        escreva(verdadeiro e efeito());
        """
        self.assertEqual(self.executar(fonte), ["executou", True])

    def test_ou_avalia_segundo_operando_quando_necessario(self):
        fonte = """
        funcao efeito() {
            escreva("executou");
            retorne verdadeiro;
        }
        escreva(falso ou efeito());
        """
        self.assertEqual(self.executar(fonte), ["executou", True])


if __name__ == "__main__":
    unittest.main()
