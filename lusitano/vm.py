from .tokens import ErroExecucao


class MaquinaVirtual:
    def __init__(self, saida=print, limite_instrucoes=1000000, rastrear=False):
        self.saida = saida
        self.limite = limite_instrucoes
        self.rastrear = rastrear
        self.variaveis = {}
        self.pilha = []

    def executar(self, codigo):
        self.variaveis = {}
        self.pilha = []
        self.funcoes = {}
        self.frames = []
        self.ambiente = self.variaveis

        for instrucao in codigo:
            if instrucao.operacao == "DEFINIR_FUNCAO":
                nome, parametros, inicio = instrucao.argumento
                self.funcoes[nome] = (parametros, inicio)

        passos = 0
        pc = 0
        while pc < len(codigo):
            instrucao = codigo[pc]
            operacao, argumento = instrucao.operacao, instrucao.argumento
            passos += 1
            if passos > self.limite:
                raise ErroExecucao(f"Limite de {self.limite} instruções excedido.")
            if self.rastrear:
                self.saida(f"[{pc:04d}] {instrucao} | pilha={self.pilha!r}")
            if operacao == "FIM":
                break
            if operacao == "DEFINIR_FUNCAO":
                pc += 1
                continue
            if operacao == "CONSTANTE":
                self.pilha.append(argumento)
            elif operacao == "CARREGAR":
                if argumento in self.ambiente:
                    self.pilha.append(self.ambiente[argumento])
                elif argumento in self.variaveis:
                    self.pilha.append(self.variaveis[argumento])
                else:
                    raise ErroExecucao(f"Variável {argumento!r} não inicializada.")
            elif operacao == "ARMAZENAR":
                if self.frames:
                    self.ambiente[argumento] = self._pop()
                else:
                    self.variaveis[argumento] = self._pop()
            elif operacao == "ESCREVER":
                self.saida(self._pop())
            elif operacao == "DESCARTAR":
                self._pop()
            elif operacao == "NEGAR":
                self.pilha.append(-self._pop())
            elif operacao == "NAO":
                self.pilha.append(not self._pop())
            elif operacao == "CONVERTER_BOOL":
                self.pilha.append(bool(self._pop()))
            elif operacao == "SALTO":
                pc = self._destino(argumento)
                continue
            elif operacao == "SALTO_SE_FALSO":
                if not self._pop():
                    pc = self._destino(argumento)
                    continue
            elif operacao == "SALTO_SE_VERDADEIRO":
                if self._pop():
                    pc = self._destino(argumento)
                    continue
            elif operacao == "CHAMAR":
                nome, quantidade = argumento
                if nome not in self.funcoes:
                    raise ErroExecucao(f"Função {nome!r} não encontrada.")
                parametros, inicio = self.funcoes[nome]
                if quantidade != len(parametros):
                    raise ErroExecucao(f"Quantidade inválida de argumentos para {nome}.")
                argumentos = [self._pop() for _ in range(quantidade)][::-1]
                self.frames.append((pc + 1, self.ambiente, len(self.pilha)))
                self.ambiente = dict(zip(parametros, argumentos))
                pc = inicio + 1
                continue
            elif operacao == "RETORNAR":
                valor = self._pop()
                if not self.frames:
                    raise ErroExecucao("Retorno sem chamada ativa.")
                retorno, anterior, base = self.frames.pop()
                self.ambiente = anterior
                self.pilha = self.pilha[:base]
                self.pilha.append(valor)
                pc = retorno
                continue
            else:
                b, a = self._pop(), self._pop()
                self.pilha.append(self._binario(operacao, a, b))
            pc += 1
        return self.variaveis

    def _destino(self, argumento):
        if not isinstance(argumento, int) or argumento < 0 or argumento >= 0x7FFFFFFF:
            raise ErroExecucao(f"Salto inválido: {argumento!r}.")
        return argumento

    def _pop(self):
        if not self.pilha:
            raise ErroExecucao("Pilha vazia: bytecode inválido.")
        return self.pilha.pop()

    @staticmethod
    def _binario(operacao, a, b):
        funcoes = {
            "SOMAR": lambda: a + b,
            "SUBTRAIR": lambda: a - b,
            "MULTIPLICAR": lambda: a * b,
            "DIVIDIR": lambda: a / b,
            "IGUAL": lambda: a == b,
            "DIFERENTE": lambda: a != b,
            "MENOR": lambda: a < b,
            "MENOR_IGUAL": lambda: a <= b,
            "MAIOR": lambda: a > b,
            "MAIOR_IGUAL": lambda: a >= b,
            "E": lambda: bool(a) and bool(b),
            "OU": lambda: bool(a) or bool(b),
        }
        try:
            if operacao not in funcoes:
                raise ErroExecucao(f"Instrução desconhecida: {operacao}.")
            return funcoes[operacao]()
        except ZeroDivisionError as erro:
            raise ErroExecucao("Divisão por zero.") from erro
        except TypeError as erro:
            raise ErroExecucao(f"Tipos incompatíveis em {operacao}.") from erro
