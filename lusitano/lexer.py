"""Analisador léxico responsável por converter texto em tokens."""

from .tokens import ErroLexico, TipoToken as T, Token


class Lexer:
    PALAVRAS = {
        "variavel": T.VARIAVEL,
        "escreva": T.ESCREVA,
        "verdadeiro": T.VERDADEIRO,
        "falso": T.FALSO,
        "nulo": T.NULO,
        "e": T.E,
        "ou": T.OU,
        "nao": T.NAO,
        "se": T.SE,
        "senao": T.SENAO,
        "enquanto": T.ENQUANTO,
        "funcao": T.FUNCAO,
        "retorne": T.RETORNE,
    }

    SIMPLES = {
        "+": T.MAIS,
        "-": T.MENOS,
        "*": T.ASTERISCO,
        "/": T.BARRA,
        "(": T.PARENTESE_ESQ,
        ")": T.PARENTESE_DIR,
        "{": T.CHAVE_ESQ,
        "}": T.CHAVE_DIR,
        ";": T.PONTO_VIRGULA,
        ",": T.VIRGULA,
    }

    PARES = {
        "=": (T.IGUAL, T.IGUAL_IGUAL),
        "!": (None, T.DIFERENTE),
        "<": (T.MENOR, T.MENOR_IGUAL),
        ">": (T.MAIOR, T.MAIOR_IGUAL),
    }

    def __init__(self, fonte):
        self.fonte = fonte
        self.i = 0
        self.linha = 1
        self.coluna = 1
        self.tokens = []

    def analisar(self):
        while self.i < len(self.fonte):
            self.inicio = self.i
            self.col_inicio = self.coluna
            caractere = self._avancar()

            if caractere in " \r\t":
                continue

            if caractere == "\n":
                self.linha += 1
                self.coluna = 1
                continue

            if caractere == "#":
                while self._espiar() not in ("\n", "\0"):
                    self._avancar()
                continue

            if caractere in self.SIMPLES:
                self._adicionar(self.SIMPLES[caractere])
                continue

            if caractere in self.PARES:
                simples, duplo = self.PARES[caractere]
                if self._espiar() == "=":
                    self._avancar()
                    self._adicionar(duplo)
                elif simples is not None:
                    self._adicionar(simples)
                else:
                    self._erro("Operador ! exige =.")
                continue

            if caractere == '"':
                self._texto()
                continue

            if caractere.isdigit():
                self._numero()
                continue

            if caractere.isalpha() or caractere == "_":
                self._identificador()
                continue

            self._erro(f"Caractere inesperado {caractere!r}.")

        self.tokens.append(Token(T.FIM, "", None, self.linha, self.coluna))
        return self.tokens

    def _avancar(self):
        caractere = self.fonte[self.i]
        self.i += 1
        self.coluna += 1
        return caractere

    def _espiar(self):
        if self.i < len(self.fonte):
            return self.fonte[self.i]
        return "\0"

    def _adicionar(self, tipo, literal=None):
        lexema = self.fonte[self.inicio:self.i]
        self.tokens.append(
            Token(tipo, lexema, literal, self.linha, self.col_inicio)
        )

    def _erro(self, mensagem):
        raise ErroLexico(
            f"{mensagem} Linha {self.linha}, coluna {self.col_inicio}."
        )

    def _texto(self):
        caracteres = []

        while self._espiar() not in ('"', "\0"):
            caractere = self._avancar()

            if caractere == "\\":
                if self._espiar() == "\0":
                    self._erro("Escape incompleto.")

                escape = self._avancar()
                mapa_escapes = {
                    "n": "\n",
                    "t": "\t",
                    '"': '"',
                    "\\": "\\",
                }

                if escape not in mapa_escapes:
                    self._erro(f"Escape inválido: {escape}.")

                caracteres.append(mapa_escapes[escape])
            else:
                if caractere == "\n":
                    self.linha += 1
                    self.coluna = 1
                caracteres.append(caractere)

        if self._espiar() == "\0":
            self._erro("Texto não terminado.")

        self._avancar()
        self._adicionar(T.TEXTO, "".join(caracteres))

    def _numero(self):
        while self._espiar().isdigit():
            self._avancar()

        if (
            self._espiar() == "."
            and self.i + 1 < len(self.fonte)
            and self.fonte[self.i + 1].isdigit()
        ):
            self._avancar()
            while self._espiar().isdigit():
                self._avancar()

        lexema = self.fonte[self.inicio:self.i]
        valor = float(lexema) if "." in lexema else int(lexema)
        self._adicionar(T.NUMERO, valor)

    def _identificador(self):
        while self._espiar().isalnum() or self._espiar() == "_":
            self._avancar()

        lexema = self.fonte[self.inicio:self.i]
        tipo = self.PALAVRAS.get(lexema, T.IDENTIFICADOR)

        if tipo == T.VERDADEIRO:
            literal = True
        elif tipo == T.FALSO:
            literal = False
        else:
            literal = None

        self._adicionar(tipo, literal)
