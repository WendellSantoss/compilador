"""Tipos de tokens, representação léxica e erros do compilador."""

from dataclasses import dataclass
from enum import Enum, auto


class TipoToken(Enum):
    NUMERO = auto()
    TEXTO = auto()
    IDENTIFICADOR = auto()
    VARIAVEL = auto()
    ESCREVA = auto()
    VERDADEIRO = auto()
    FALSO = auto()
    NULO = auto()
    SE = auto()
    SENAO = auto()
    ENQUANTO = auto()
    FUNCAO = auto()
    RETORNE = auto()
    MAIS = auto()
    MENOS = auto()
    ASTERISCO = auto()
    BARRA = auto()
    PARENTESE_ESQ = auto()
    PARENTESE_DIR = auto()
    CHAVE_ESQ = auto()
    CHAVE_DIR = auto()
    IGUAL = auto()
    IGUAL_IGUAL = auto()
    DIFERENTE = auto()
    MENOR = auto()
    MENOR_IGUAL = auto()
    MAIOR = auto()
    MAIOR_IGUAL = auto()
    E = auto()
    OU = auto()
    NAO = auto()
    PONTO_VIRGULA = auto()
    VIRGULA = auto()
    FIM = auto()


@dataclass(frozen=True)
class Token:
    tipo: TipoToken
    lexema: str
    literal: object
    linha: int
    coluna: int


class ErroCompilacao(Exception):
    """Erro-base para falhas ocorridas durante a compilação ou execução."""


class ErroLexico(ErroCompilacao):
    """Erro encontrado durante a análise léxica."""


class ErroSintatico(ErroCompilacao):
    """Erro encontrado durante a análise sintática."""


class ErroSemantico(ErroCompilacao):
    """Erro encontrado durante a validação semântica."""


class ErroExecucao(ErroCompilacao):
    """Erro encontrado durante a execução na máquina virtual."""
