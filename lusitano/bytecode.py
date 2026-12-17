from dataclasses import dataclass
from . import ast

@dataclass(frozen=True)
class Instrucao:
    operacao: str
    argumento: object = None

    def __str__(self):
        return self.operacao if self.argumento is None else f"{self.operacao} {self.argumento!r}"


class GeradorBytecode:
    OPERADORES = {
        "+": "SOMAR", "-": "SUBTRAIR", "*": "MULTIPLICAR", "/": "DIVIDIR",
        "==": "IGUAL", "!=": "DIFERENTE", "<": "MENOR", "<=": "MENOR_IGUAL",
        ">": "MAIOR", ">=": "MAIOR_IGUAL", "e": "E", "ou": "OU",
    }

    def gerar(self, comandos):
        self.codigo = []
        for comando in comandos:
            self._comando(comando)
        self._emitir("FIM")
        return self.codigo

    def _emitir(self, operacao, argumento=None):
        self.codigo.append(Instrucao(operacao, argumento))
        return len(self.codigo) - 1

    def _corrigir(self, posicao, destino):
        self.codigo[posicao] = Instrucao(self.codigo[posicao].operacao, destino)

    def _comando(self, c):
        if isinstance(c, ast.Funcao):
            salto = self._emitir("SALTO")
            inicio = len(self.codigo)
            self._emitir("DEFINIR_FUNCAO", (c.nome, tuple(c.parametros), inicio))
            self._comando(c.corpo)
            self._emitir("CONSTANTE", None)
            self._emitir("RETORNAR")
            self._corrigir(salto, len(self.codigo))
        elif isinstance(c, ast.Retorno):
            self._expr(c.valor) if c.valor is not None else self._emitir("CONSTANTE", None)
            self._emitir("RETORNAR")
        elif isinstance(c, ast.Declaracao):
            self._expr(c.inicializador) if c.inicializador is not None else self._emitir("CONSTANTE", None)
            self._emitir("ARMAZENAR", c.nome)
        elif isinstance(c, ast.Atribuicao):
            self._expr(c.valor)
            self._emitir("ARMAZENAR", c.nome)
        elif isinstance(c, ast.Escrita):
            self._expr(c.expressao)
            self._emitir("ESCREVER")
        elif isinstance(c, ast.ExpressaoStmt):
            self._expr(c.expressao)
            self._emitir("DESCARTAR")
        elif isinstance(c, ast.Bloco):
            for item in c.comandos:
                self._comando(item)
        elif isinstance(c, ast.Condicional):
            self._expr(c.condicao)
            falso = self._emitir("SALTO_SE_FALSO")
            self._comando(c.entao)
            if c.senao is not None:
                fim = self._emitir("SALTO")
                self._corrigir(falso, len(self.codigo))
                self._comando(c.senao)
                self._corrigir(fim, len(self.codigo))
            else:
                self._corrigir(falso, len(self.codigo))
        elif isinstance(c, ast.Enquanto):
            inicio = len(self.codigo)
            self._expr(c.condicao)
            fim = self._emitir("SALTO_SE_FALSO")
            self._comando(c.corpo)
            self._emitir("SALTO", inicio)
            self._corrigir(fim, len(self.codigo))

    def _expr(self, e):
        if isinstance(e, ast.Literal):
            self._emitir("CONSTANTE", e.valor)
        elif isinstance(e, ast.Variavel):
            self._emitir("CARREGAR", e.nome)
        elif isinstance(e, ast.Chamada):
            for argumento in e.argumentos:
                self._expr(argumento)
            self._emitir("CHAMAR", (e.nome, len(e.argumentos)))
        elif isinstance(e, ast.Agrupamento):
            self._expr(e.expressao)
        elif isinstance(e, ast.Unaria):
            self._expr(e.direita)
            self._emitir("NEGAR" if e.operador == "-" else "NAO")
        elif isinstance(e, ast.Binaria):
            if e.operador == "e":
                self._expr(e.esquerda)
                falso = self._emitir("SALTO_SE_FALSO")
                self._expr(e.direita)
                self._emitir("CONVERTER_BOOL")
                fim = self._emitir("SALTO")
                self._corrigir(falso, len(self.codigo))
                self._emitir("CONSTANTE", False)
                self._corrigir(fim, len(self.codigo))
            elif e.operador == "ou":
                self._expr(e.esquerda)
                verdadeiro = self._emitir("SALTO_SE_VERDADEIRO")
                self._expr(e.direita)
                self._emitir("CONVERTER_BOOL")
                fim = self._emitir("SALTO")
                self._corrigir(verdadeiro, len(self.codigo))
                self._emitir("CONSTANTE", True)
                self._corrigir(fim, len(self.codigo))
            else:
                self._expr(e.esquerda)
                self._expr(e.direita)
                self._emitir(self.OPERADORES[e.operador])
