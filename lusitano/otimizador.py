"""Otimizações locais aplicadas à árvore sintática abstrata."""

from . import ast


class Otimizador:
    """Aplica dobra de constantes e simplificações seguras na AST."""

    def otimizar(self, comandos):
        return [self._comando(comando) for comando in comandos]

    def _comando(self, comando):
        if isinstance(comando, ast.Declaracao):
            inicializador = (
                self._expressao(comando.inicializador)
                if comando.inicializador is not None
                else None
            )
            return ast.Declaracao(comando.nome, inicializador)

        if isinstance(comando, ast.Atribuicao):
            return ast.Atribuicao(
                comando.nome,
                self._expressao(comando.valor),
            )

        if isinstance(comando, ast.Escrita):
            return ast.Escrita(self._expressao(comando.expressao))

        if isinstance(comando, ast.ExpressaoStmt):
            return ast.ExpressaoStmt(self._expressao(comando.expressao))

        if isinstance(comando, ast.Bloco):
            return ast.Bloco(self.otimizar(comando.comandos))

        if isinstance(comando, ast.Funcao):
            return ast.Funcao(
                comando.nome,
                comando.parametros,
                self._comando(comando.corpo),
            )

        if isinstance(comando, ast.Retorno):
            valor = (
                self._expressao(comando.valor)
                if comando.valor is not None
                else None
            )
            return ast.Retorno(valor)

        if isinstance(comando, ast.Condicional):
            condicao = self._expressao(comando.condicao)
            bloco_entao = self._comando(comando.entao)
            bloco_senao = (
                self._comando(comando.senao)
                if comando.senao is not None
                else None
            )

            if isinstance(condicao, ast.Literal):
                if bool(condicao.valor):
                    return bloco_entao
                return bloco_senao or ast.Bloco([])

            return ast.Condicional(condicao, bloco_entao, bloco_senao)

        if isinstance(comando, ast.Enquanto):
            return ast.Enquanto(
                self._expressao(comando.condicao),
                self._comando(comando.corpo),
            )

        return comando

    def _expressao(self, expressao):
        if expressao is None:
            return None

        if isinstance(expressao, ast.Chamada):
            argumentos = [
                self._expressao(argumento)
                for argumento in expressao.argumentos
            ]
            return ast.Chamada(expressao.nome, argumentos)

        if isinstance(expressao, ast.Agrupamento):
            return self._expressao(expressao.expressao)

        if isinstance(expressao, ast.Unaria):
            direita = self._expressao(expressao.direita)

            if isinstance(direita, ast.Literal):
                try:
                    if expressao.operador == "-":
                        return ast.Literal(-direita.valor)
                    return ast.Literal(not direita.valor)
                except TypeError:
                    pass

            return ast.Unaria(expressao.operador, direita)

        if isinstance(expressao, ast.Binaria):
            esquerda = self._expressao(expressao.esquerda)
            direita = self._expressao(expressao.direita)

            if isinstance(esquerda, ast.Literal) and isinstance(direita, ast.Literal):
                operadores = {
                    "+": lambda: esquerda.valor + direita.valor,
                    "-": lambda: esquerda.valor - direita.valor,
                    "*": lambda: esquerda.valor * direita.valor,
                    "/": lambda: esquerda.valor / direita.valor,
                    "==": lambda: esquerda.valor == direita.valor,
                    "!=": lambda: esquerda.valor != direita.valor,
                    "<": lambda: esquerda.valor < direita.valor,
                    "<=": lambda: esquerda.valor <= direita.valor,
                    ">": lambda: esquerda.valor > direita.valor,
                    ">=": lambda: esquerda.valor >= direita.valor,
                    "e": lambda: bool(esquerda.valor) and bool(direita.valor),
                    "ou": lambda: bool(esquerda.valor) or bool(direita.valor),
                }

                try:
                    if expressao.operador == "/" and direita.valor == 0:
                        return ast.Binaria(esquerda, expressao.operador, direita)
                    return ast.Literal(operadores[expressao.operador]())
                except (TypeError, ValueError, KeyError, ZeroDivisionError):
                    pass

            return ast.Binaria(esquerda, expressao.operador, direita)

        return expressao
