from dataclasses import dataclass
from enum import Enum, auto
class TipoToken(Enum):
 NUMERO=auto(); TEXTO=auto(); IDENTIFICADOR=auto(); VARIAVEL=auto(); ESCREVA=auto(); VERDADEIRO=auto(); FALSO=auto(); NULO=auto(); SE=auto(); SENAO=auto(); ENQUANTO=auto(); FUNCAO=auto(); RETORNE=auto(); MAIS=auto(); MENOS=auto(); ASTERISCO=auto(); BARRA=auto(); PARENTESE_ESQ=auto(); PARENTESE_DIR=auto(); CHAVE_ESQ=auto(); CHAVE_DIR=auto(); IGUAL=auto(); IGUAL_IGUAL=auto(); DIFERENTE=auto(); MENOR=auto(); MENOR_IGUAL=auto(); MAIOR=auto(); MAIOR_IGUAL=auto(); E=auto(); OU=auto(); NAO=auto(); PONTO_VIRGULA=auto(); VIRGULA=auto(); FIM=auto()
@dataclass(frozen=True)
class Token:
 tipo: TipoToken
 lexema: str
 literal: object
 linha: int
 coluna: int
class ErroCompilacao(Exception): pass
class ErroLexico(ErroCompilacao): pass
class ErroSintatico(ErroCompilacao): pass
class ErroSemantico(ErroCompilacao): pass
class ErroExecucao(ErroCompilacao): pass
