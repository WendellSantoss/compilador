"""Definições dos nós da árvore sintática abstrata (AST)."""

from dataclasses import dataclass


@dataclass
class Literal:
    valor: object


@dataclass
class Variavel:
    nome: str


@dataclass
class Chamada:
    nome: str
    argumentos: list


@dataclass
class Agrupamento:
    expressao: object


@dataclass
class Unaria:
    operador: str
    direita: object


@dataclass
class Binaria:
    esquerda: object
    operador: str
    direita: object


@dataclass
class Declaracao:
    nome: str
    inicializador: object


@dataclass
class Atribuicao:
    nome: str
    valor: object


@dataclass
class Escrita:
    expressao: object


@dataclass
class ExpressaoStmt:
    expressao: object


@dataclass
class Bloco:
    comandos: list


@dataclass
class Condicional:
    condicao: object
    entao: object
    senao: object = None


@dataclass
class Enquanto:
    condicao: object
    corpo: object


@dataclass
class Funcao:
    nome: str
    parametros: list
    corpo: object


@dataclass
class Retorno:
    valor: object
