"""Validação semântica de declarações, escopos e chamadas."""

from . import ast
from .tokens import ErroSemantico


class AnalisadorSemantico:
    """Verifica consistência de nomes e contextos antes da geração de código."""

    def analisar(self, comandos):
        self.funcoes = {
            comando.nome: len(comando.parametros)
            for comando in comandos
            if isinstance(comando, ast.Funcao)
        }

        quantidade_funcoes = sum(
            isinstance(comando, ast.Funcao)
            for comando in comandos
        )
        if len(self.funcoes) != quantidade_funcoes:
            raise ErroSemantico("Nome de função duplicado.")

        self.escopos = [set()]
        self.em_funcao = False
        self._analisar_comandos(comandos)
        return True

    def _analisar_comandos(self, comandos):
        for comando in comandos:
            if isinstance(comando, ast.Funcao):
                self._analisar_funcao(comando)

            elif isinstance(comando, ast.Retorno):
                if not self.em_funcao:
                    raise ErroSemantico(
                        "retorne só pode ser usado dentro de uma função."
                    )
                if comando.valor is not None:
                    self._analisar_expressao(comando.valor)

            elif isinstance(comando, ast.Declaracao):
                if self._declarada(comando.nome):
                    raise ErroSemantico(
                        f"Variável {comando.nome!r} já declarada em escopo visível."
                    )
                if comando.inicializador is not None:
                    self._analisar_expressao(comando.inicializador)
                self.escopos[-1].add(comando.nome)

            elif isinstance(comando, ast.Atribuicao):
                if not self._declarada(comando.nome):
                    raise ErroSemantico(
                        f"Variável {comando.nome!r} não declarada."
                    )
                self._analisar_expressao(comando.valor)

            elif isinstance(comando, ast.Escrita):
                self._analisar_expressao(comando.expressao)

            elif isinstance(comando, ast.ExpressaoStmt):
                self._analisar_expressao(comando.expressao)

            elif isinstance(comando, ast.Bloco):
                self.escopos.append(set())
                self._analisar_comandos(comando.comandos)
                self.escopos.pop()

            elif isinstance(comando, ast.Condicional):
                self._analisar_expressao(comando.condicao)
                self._analisar_comandos([comando.entao])
                if comando.senao is not None:
                    self._analisar_comandos([comando.senao])

            elif isinstance(comando, ast.Enquanto):
                self._analisar_expressao(comando.condicao)
                self._analisar_comandos([comando.corpo])

    def _analisar_funcao(self, funcao):
        if funcao.nome in self.escopos[0]:
            raise ErroSemantico(
                f"Nome {funcao.nome!r} já declarado."
            )

        escopos_anteriores = self.escopos
        estado_anterior = self.em_funcao
        self.escopos = [set(), set(funcao.parametros)]
        self.em_funcao = True

        if len(set(funcao.parametros)) != len(funcao.parametros):
            raise ErroSemantico(
                f"Parâmetros duplicados em {funcao.nome}."
            )

        self._analisar_comandos(funcao.corpo.comandos)
        self.escopos = escopos_anteriores
        self.em_funcao = estado_anterior
        self.escopos[0].add(funcao.nome)

    def _declarada(self, nome):
        return any(
            nome in escopo
            for escopo in reversed(self.escopos)
        )

    def _analisar_expressao(self, expressao):
        if (
            isinstance(expressao, ast.Variavel)
            and not self._declarada(expressao.nome)
        ):
            raise ErroSemantico(
                f"Variável {expressao.nome!r} não declarada."
            )

        if isinstance(expressao, ast.Chamada):
            if expressao.nome not in self.funcoes:
                raise ErroSemantico(
                    f"Função {expressao.nome!r} não declarada."
                )

            quantidade_esperada = self.funcoes[expressao.nome]
            quantidade_recebida = len(expressao.argumentos)
            if quantidade_recebida != quantidade_esperada:
                raise ErroSemantico(
                    f"Função {expressao.nome!r} espera "
                    f"{quantidade_esperada} argumento(s), "
                    f"recebeu {quantidade_recebida}."
                )

            for argumento in expressao.argumentos:
                self._analisar_expressao(argumento)

        elif isinstance(expressao, ast.Binaria):
            self._analisar_expressao(expressao.esquerda)
            self._analisar_expressao(expressao.direita)

        elif isinstance(expressao, ast.Unaria):
            self._analisar_expressao(expressao.direita)

        elif isinstance(expressao, ast.Agrupamento):
            self._analisar_expressao(expressao.expressao)
