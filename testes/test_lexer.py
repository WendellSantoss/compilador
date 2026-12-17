import unittest
from lusitano.lexer import Lexer
from lusitano.tokens import TipoToken

class TesteLexer(unittest.TestCase):
    def test_palavra_e_numero(self):
        t=Lexer("variavel idade = 21;").analisar(); self.assertEqual(t[0].tipo,TipoToken.VARIAVEL); self.assertEqual(t[3].literal,21)
    def test_texto_escape(self): self.assertEqual(Lexer('"linha\\nseguinte"').analisar()[0].literal,"linha\nseguinte")

if __name__=="__main__": unittest.main()
