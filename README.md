# LUSITANO — Compilador de uma linguagem de programação própria

O **Lusitano** é um compilador educacional desenvolvido em Python. O projeto implementa um pipeline de compilação completo para uma linguagem autoral em português: análise léxica, análise sintática, construção de AST, validação semântica, otimização, geração de bytecode e execução em uma máquina virtual baseada em pilha.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python)
![Linguagem](https://img.shields.io/badge/Linguagem-Lusitano-254E70?style=for-the-badge)
![Licença](https://img.shields.io/badge/Licen%C3%A7a-MIT-16845B?style=for-the-badge)

## Visão geral

O projeto foi organizado em fases independentes para facilitar estudo, manutenção e evolução. Cada etapa recebe uma estrutura definida da etapa anterior e produz uma representação adequada para a próxima.

```text
Código-fonte (.lus)
       |
       v
 Analisador léxico
       |
       v
 Fluxo de tokens
       |
       v
 Analisador sintático
       |
       v
 Árvore sintática abstrata (AST)
       |
       +----> Otimizador opcional
       |
       v
 Analisador semântico
       |
       v
 Gerador de bytecode
       |
       v
 Máquina virtual de pilha
       |
       v
     Saída
```

## Funcionalidades implementadas

### Linguagem
- Variáveis e atribuições.
- Literais inteiros, decimais, textos, booleanos e nulo.
- Operadores aritméticos, relacionais e lógicos.
- Expressões com precedência.
- Blocos e escopos léxicos.
- Condicionais `se` e `senao`.
- Laços `enquanto`.
- Funções com parâmetros posicionais.
- Retorno de valores.
- Chamadas recursivas.

### Compilador
- Tokens com linha e coluna.
- Parser por descida recursiva.
- AST representada por dataclasses.
- Verificação de declarações e referências.
- Validação de nomes e quantidade de argumentos de funções.
- Geração de instruções de pilha.
- Saltos absolutos para controle de fluxo.
- Dobra de constantes opcional.

### Máquina virtual
- Pilha de operandos.
- Ambiente de variáveis.
- Quadros de chamada de função.
- Suporte à recursão.
- Limite de instruções por execução.
- Rastreamento de instruções e pilha.
- Tratamento de divisão por zero e operações incompatíveis.

## Estrutura do repositório

```text
compilador/
├── .github/
│   └── workflows/
│       └── testes.yml
├── docs/
│   ├── arquitetura.md
│   ├── funcoes.md
│   ├── gramatica.md
│   ├── linguagem.md
│   └── maquina-virtual.md
├── exemplos/
│   ├── controle_fluxo.lus
│   ├── expressoes.lus
│   ├── funcoes.lus
│   └── ola.lus
├── lusitano/
│   ├── __init__.py
│   ├── __main__.py
│   ├── ast.py
│   ├── bytecode.py
│   ├── compilador.py
│   ├── lexer.py
│   ├── otimizador.py
│   ├── parser.py
│   ├── semantica.py
│   ├── tokens.py
│   └── vm.py
├── testes/
│   ├── test_compilador.py
│   ├── test_controle_fluxo.py
│   ├── test_funcoes.py
│   └── test_lexer.py
├── .gitignore
├── LICENSE
├── README.md
└── pyproject.toml
```

## Requisitos

- Python 3.11 ou superior.
- Git.
- Terminal compatível com execução de comandos Python.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/WendellSantoss/compilador.git
cd compilador
```

Crie e ative um ambiente virtual:

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux ou macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale o pacote em modo editável:

```bash
python -m pip install -e .
```

## Primeiro programa

Crie um arquivo `ola.lus`:

```lusitano
variavel linguagem = "Lusitano";
escreva("Olá, " + linguagem + "!");
```

Execute:

```bash
python -m lusitano ola.lus
```

Também é possível executar os exemplos versionados:

```bash
python -m lusitano exemplos/ola.lus
python -m lusitano exemplos/expressoes.lus
python -m lusitano exemplos/controle_fluxo.lus
python -m lusitano exemplos/funcoes.lus
```

## Sintaxe da linguagem

### Variáveis e expressões

```lusitano
variavel largura = 12;
variavel altura = 8;
variavel area = largura * altura;
escreva(area);
```

### Condicionais

```lusitano
variavel nota = 8;
se (nota >= 7) {
    escreva("Aprovado");
} senao {
    escreva("Em recuperação");
}
```

### Repetição

```lusitano
variavel contador = 0;
enquanto (contador < 5) {
    escreva(contador);
    contador = contador + 1;
}
```

### Funções e retorno

```lusitano
funcao soma(a, b) {
    retorne a + b;
}

variavel resultado = soma(20, 22);
escreva(resultado);
```

### Recursão

```lusitano
funcao fatorial(n) {
    se (n <= 1) {
        retorne 1;
    }
    retorne n * fatorial(n - 1);
}

escreva(fatorial(5));
```

Saída esperada:

```text
120
```

## Operadores

| Categoria | Operadores |
|---|---|
| Aritméticos | `+`, `-`, `*`, `/` |
| Comparação | `==`, `!=`, `<`, `<=`, `>`, `>=` |
| Lógicos | `e`, `ou`, `nao` |

Precedência, da menor para a maior: `ou`, `e`, igualdade, comparação, adição/subtração, multiplicação/divisão e operadores unários.

## Interface de linha de comando

```bash
python -m lusitano arquivo.lus
```

| Opção | Finalidade |
|---|---|
| `--tokens` | Exibe tokens, lexemas e posições |
| `--bytecode` | Exibe as instruções geradas |
| `--somente-compilar` | Compila sem executar o programa |
| `--otimizar` | Ativa a dobra de constantes |
| `--rastrear` | Mostra instruções e estado da pilha durante a execução |
| `--limite N` | Define o limite de instruções executadas |

Exemplos:

```bash
python -m lusitano exemplos/funcoes.lus --bytecode
python -m lusitano exemplos/funcoes.lus --otimizar
python -m lusitano exemplos/funcoes.lus --rastrear --limite 10000
python -m lusitano exemplos/controle_fluxo.lus --somente-compilar
```

## Bytecode

O compilador emite instruções para uma máquina virtual de pilha. Entre as operações implementadas estão:

| Instrução | Operação |
|---|---|
| `CONSTANTE` | Empilha um literal |
| `CARREGAR` | Recupera uma variável |
| `ARMAZENAR` | Armazena o topo da pilha |
| `SOMAR`, `SUBTRAIR` | Operações aritméticas |
| `MULTIPLICAR`, `DIVIDIR` | Operações aritméticas |
| `ESCREVER` | Envia valor à saída |
| `SALTO` | Altera o contador de programa |
| `SALTO_SE_FALSO` | Salta conforme condição |
| `DEFINIR_FUNCAO` | Registra metadados da função |
| `CHAMAR` | Cria quadro de chamada |
| `RETORNAR` | Restaura o contexto chamador |
| `FIM` | Encerra o programa |

## Testes automatizados

Execute toda a suíte:

```bash
python -m unittest discover -s testes -v
```

A integração contínua está configurada para Python 3.11, 3.12 e 3.13. O workflow instala o projeto, executa os testes e executa os programas de exemplo.

Acompanhe as execuções em [GitHub Actions](https://github.com/WendellSantoss/compilador/actions).

## Documentação técnica

- [Arquitetura](docs/arquitetura.md)
- [Gramática formal](docs/gramatica.md)
- [Especificação da linguagem](docs/linguagem.md)
- [Funções e recursão](docs/funcoes.md)
- [Máquina virtual](docs/maquina-virtual.md)
- [Roadmap técnico](docs/roadmap.md)

## Limitações conhecidas

O Lusitano é um projeto educacional em evolução. A implementação atual não deve ser confundida com um compilador de produção. Ainda não há sistema de tipos estático completo, arrays, estruturas, módulos, closures, tratamento de exceções na linguagem, recuperação sintática avançada, depurador com breakpoints ou geração de código nativo. A otimização disponível realiza dobra de constantes, sem análise global de fluxo de dados.

As variáveis locais de funções possuem ambiente próprio. O modelo atual não implementa closures nem captura de variáveis externas. Funções são declaradas no nível superior e não são valores de primeira classe.

## Roadmap

- [x] Análise léxica e sintática.
- [x] Árvore sintática abstrata.
- [x] Análise semântica básica.
- [x] Bytecode e máquina virtual.
- [x] Variáveis e expressões.
- [x] Condicionais e laços.
- [x] Escopos de bloco.
- [x] Otimização por dobra de constantes.
- [x] Funções, parâmetros e retorno.
- [x] Chamadas recursivas.
- [x] Avaliação lógica com curto-circuito.
- [x] Testes automatizados e integração contínua.
- [ ] Sistema de tipos estático.
- [ ] Arrays e estruturas de dados.
- [ ] Recuperação de erros sintáticos.
- [ ] Depurador interativo e breakpoints.
- [ ] Otimizações globais e eliminação de código morto.
- [ ] Serialização e validação de bytecode.
- [ ] Backend de código nativo.

## Contribuição

Contribuições podem ser organizadas por issues e pull requests. Antes de enviar alterações, execute a suíte de testes e descreva o comportamento incluído, as decisões de implementação e eventuais limitações.

## Licença

Distribuído sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE).
