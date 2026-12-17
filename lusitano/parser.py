"""Analisador sintático recursivo descendente da linguagem Lusitano."""

from . import ast
from .tokens import ErroSintatico, TipoToken as T


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0

    def analisar(self):
        comandos = []
        while not self._ver(T.FIM):
            comandos.append(self._declaracao())
        return comandos

    def _declaracao(self):
        if self._aceitar(T.FUNCAO):
            nome = self._consumir(
                T.IDENTIFICADOR,
                "Esperado nome da função.",
            ).lexema
            self._consumir(T.PARENTESE_ESQ, "Esperado ( após nome.")

            parametros = []
            if not self._ver(T.PARENTESE_DIR):
                while True:
                    parametro = self._consumir(
                        T.IDENTIFICADOR,
                        "Esperado parâmetro.",
                    ).lexema
                    parametros.append(parametro)
                    if not self._aceitar(T.VIRGULA):
                        break

            self._consumir(T.PARENTESE_DIR, "Esperado ).")
            corpo = self._declaracao()

            if not isinstance(corpo, ast.Bloco):
                raise ErroSintatico("O corpo da função deve ser um bloco.")

            return ast.Funcao(nome, parametros, corpo)

        if self._aceitar(T.RETORNE):
            valor = None if self._ver(T.PONTO_VIRGULA) else self._expressao()
            self._consumir(T.PONTO_VIRGULA, "Esperado ; após retorno.")
            return ast.Retorno(valor)

        if self._aceitar(T.VARIAVEL):
            nome = self._consumir(
                T.IDENTIFICADOR,
                "Esperado nome da variável.",
            ).lexema
            valor = self._expressao() if self._aceitar(T.IGUAL) else None
            self._consumir(T.PONTO_VIRGULA, "Esperado ; após declaração.")
            return ast.Declaracao(nome, valor)

        if self._aceitar(T.ESCREVA):
            self._consumir(T.PARENTESE_ESQ, "Esperado (.")
            valor = self._expressao()
            self._consumir(T.PARENTESE_DIR, "Esperado ).")
            self._consumir(T.PONTO_VIRGULA, "Esperado ;.")
            return ast.Escrita(valor)

        if self._aceitar(T.SE):
            self._consumir(T.PARENTESE_ESQ, "Esperado ( após se.")
            condicao = self._expressao()
            self._consumir(T.PARENTESE_DIR, "Esperado ).")
            bloco_entao = self._declaracao()
            bloco_senao = (
                self._declaracao()
                if self._aceitar(T.SENAO)
                else None
            )
            return ast.Condicional(condicao, bloco_entao, bloco_senao)

        if self._aceitar(T.ENQUANTO):
            self._consumir(T.PARENTESE_ESQ, "Esperado ( após enquanto.")
            condicao = self._expressao()
            self._consumir(T.PARENTESE_DIR, "Esperado ).")
            return ast.Enquanto(condicao, self._declaracao())

        if self._aceitar(T.CHAVE_ESQ):
            comandos = []
            while not self._ver(T.CHAVE_DIR) and not self._ver(T.FIM):
                comandos.append(self._declaracao())
            self._consumir(T.CHAVE_DIR, "Esperado } para fechar bloco.")
            return ast.Bloco(comandos)

        if (
            self._ver(T.IDENTIFICADOR)
            and self._proximo().tipo == T.IGUAL
        ):
            nome = self._avancar().lexema
            self._avancar()
            valor = self._expressao()
            self._consumir(T.PONTO_VIRGULA, "Esperado ; após atribuição.")
            return ast.Atribuicao(nome, valor)

        valor = self._expressao()
        self._consumir(T.PONTO_VIRGULA, "Esperado ; após expressão.")
        return ast.ExpressaoStmt(valor)

    def _expressao(self):
        return self._ou()

    def _ou(self):
        expressao = self._e()
        while self._aceitar(T.OU):
            expressao = ast.Binaria(expressao, "ou", self._e())
        return expressao

    def _e(self):
        expressao = self._igualdade()
        while self._aceitar(T.E):
            expressao = ast.Binaria(expressao, "e", self._igualdade())
        return expressao

    def _igualdade(self):
        expressao = self._comparacao()
        while self._aceitar(T.IGUAL_IGUAL, T.DIFERENTE):
            operador = self._anterior().lexema
            expressao = ast.Binaria(
                expressao,
                operador,
                self._comparacao(),
            )
        return expressao

    def _comparacao(self):
        expressao = self._termo()
        while self._aceitar(
            T.MAIOR,
            T.MAIOR_IGUAL,
            T.MENOR,
            T.MENOR_IGUAL,
        ):
            operador = self._anterior().lexema
            expressao = ast.Binaria(
                expressao,
                operador,
                self._termo(),
            )
        return expressao

    def _termo(self):
        expressao = self._fator()
        while self._aceitar(T.MAIS, T.MENOS):
            operador = self._anterior().lexema
            expressao = ast.Binaria(
                expressao,
                operador,
                self._fator(),
            )
        return expressao

    def _fator(self):
        expressao = self._unaria()
        while self._aceitar(T.ASTERISCO, T.BARRA):
            operador = self._anterior().lexema
            expressao = ast.Binaria(
                expressao,
                operador,
                self._unaria(),
            )
        return expressao

    def _unaria(self):
        if self._aceitar(T.MENOS, T.NAO):
            operador = self._anterior().lexema
            return ast.Unaria(operador, self._unaria())
        return self._primaria()

    def _primaria(self):
        if self._aceitar(T.FALSO):
            return ast.Literal(False)

        if self._aceitar(T.VERDADEIRO):
            return ast.Literal(True)

        if self._aceitar(T.NULO):
            return ast.Literal(None)

        if self._aceitar(T.NUMERO, T.TEXTO):
            return ast.Literal(self._anterior().literal)

        if self._aceitar(T.IDENTIFICADOR):
            nome = self._anterior().lexema

            if self._aceitar(T.PARENTESE_ESQ):
                argumentos = []
                if not self._ver(T.PARENTESE_DIR):
                    while True:
                        argumentos.append(self._expressao())
                        if not self._aceitar(T.VIRGULA):
                            break

                self._consumir(
                    T.PARENTESE_DIR,
                    "Esperado ) após argumentos.",
                )
                return ast.Chamada(nome, argumentos)

            return ast.Variavel(nome)

        if self._aceitar(T.PARENTESE_ESQ):
            expressao = self._expressao()
            self._consumir(T.PARENTESE_DIR, "Esperado ).")
            return ast.Agrupamento(expressao)

        token = self._atual()
        raise ErroSintatico(
            f"Expressão inválida na linha {token.linha}, "
            f"coluna {token.coluna}: {token.lexema!r}."
        )

    def _aceitar(self, *tipos):
        for tipo in tipos:
            if self._ver(tipo):
                self._avancar()
                return True
        return False

    def _consumir(self, tipo, mensagem):
        if self._ver(tipo):
            return self._avancar()

        token = self._atual()
        raise ErroSintatico(
            f"{mensagem} Linha {token.linha}, coluna {token.coluna}."
        )

    def _ver(self, tipo):
        return self._atual().tipo == tipo

    def _avancar(self):
        if not self._ver(T.FIM):
            self.i += 1
        return self._anterior()

    def _atual(self):
        return self.tokens[self.i]

    def _anterior(self):
        return self.tokens[self.i - 1]

    def _proximo(self):
        indice = min(self.i + 1, len(self.tokens) - 1)
        return self.tokens[indice]
