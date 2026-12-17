# LUSITANO — Compilador de uma linguagem própria

Compilador educacional em Python com análise léxica, sintática e semântica, árvore sintática abstrata, geração de bytecode, máquina virtual de pilha, controle de fluxo, otimização local e interface de linha de comando.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python)
![Projeto](https://img.shields.io/badge/projeto-compilador-175D8D?style=for-the-badge)
![Licença](https://img.shields.io/badge/licença-MIT-16845B?style=for-the-badge)

## Arquitetura

Código-fonte → Lexer → Parser → AST → Otimizador opcional → Análise semântica → Bytecode → Máquina virtual.

| Módulo | Responsabilidade |
|---|---|
| lexer.py | Reconhece tokens, literais, operadores, comentários e posições |
| parser.py | Implementa descida recursiva e precedência |
| ast.py | Representa expressões, declarações e controle de fluxo |
| semantica.py | Verifica nomes, declarações duplicadas e escopos |
| otimizador.py | Realiza dobra de constantes |
| bytecode.py | Emite instruções e endereços de salto |
| vm.py | Executa bytecode com pilha, contador de programa e limite |
| compilador.py | Coordena as fases |
| __main__.py | Disponibiliza a CLI |

## Recursos

- Lexer com linha e coluna.
- Parser com precedência de operadores.
- Variáveis, atribuições e expressões.
- Tipos dinâmicos: números, textos, booleanos e nulo.
- Operadores aritméticos, relacionais e lógicos.
- Blocos e escopos léxicos.
- Condicionais se/senao.
- Laços enquanto.
- Bytecode de pilha com saltos.
- Otimização de constantes.
- Rastreamento de execução e limite de instruções.
- Testes unitários e integração contínua.

## Instalação

Requer Python 3.11 ou superior.

    git clone https://github.com/WendellSantoss/compilador.git
    cd compilador
    python -m venv .venv

Windows PowerShell:

    .venv\Scripts\Activate.ps1

Linux/macOS:

    source .venv/bin/activate

Instalação:

    python -m pip install -e .

## Primeiro programa

    variavel nome = "Lusitano";
    escreva("Olá, " + nome + "!");

Execute com:

    python -m lusitano exemplos/ola.lus

## Controle de fluxo

    variavel nota = 8;
    se (nota >= 7) {
        escreva("Aprovado");
    } senao {
        escreva("Em recuperação");
    }

    variavel i = 0;
    enquanto (i < 3) {
        escreva(i);
        i = i + 1;
    }

## CLI

| Parâmetro | Descrição |
|---|---|
| --tokens | Lista tokens com posições |
| --bytecode | Exibe as instruções emitidas |
| --somente-compilar | Valida sem executar |
| --otimizar | Aplica dobra de constantes |
| --rastrear | Exibe cada instrução e o estado da pilha |
| --limite N | Define o máximo de instruções |

Exemplos:

    python -m lusitano exemplos/controle_fluxo.lus --bytecode
    python -m lusitano exemplos/controle_fluxo.lus --otimizar
    python -m lusitano exemplos/controle_fluxo.lus --rastrear --limite 5000
    python -m lusitano exemplos/controle_fluxo.lus --somente-compilar

## Testes

    python -m unittest discover -s testes -v

A automação do GitHub Actions executa os testes em Python 3.11, 3.12 e 3.13.

## Estrutura

    compilador/
    ├── .github/workflows/
    ├── docs/
    ├── exemplos/
    ├── lusitano/
    ├── testes/
    ├── LICENSE
    ├── README.md
    └── pyproject.toml

## Documentação

- docs/arquitetura.md
- docs/gramatica.md
- docs/linguagem.md
- docs/maquina-virtual.md

## Limitações técnicas conhecidas

Esta versão executa bytecode próprio em uma VM interpretada. Não gera executáveis nativos. O otimizador implementa dobra local de constantes e não faz análise global de fluxo, eliminação de código morto ou alocação de registradores. A linguagem ainda não possui funções, arrays, classes, módulos ou sistema de tipos estático completo. Essas capacidades não são apresentadas como prontas.

## Roadmap

- [x] Análise léxica e sintática
- [x] AST e análise semântica
- [x] Bytecode e máquina virtual
- [x] Condicionais e laços
- [x] Escopos de bloco
- [x] Dobra de constantes
- [x] Rastreamento de execução
- [ ] Funções, parâmetros e retorno
- [ ] Sistema de tipos estático completo
- [ ] Recuperação de erros
- [ ] Otimização de fluxo e código morto
- [ ] Depurador interativo e breakpoints
- [ ] Bytecode serializável
- [ ] Backend nativo

## Licença

Licença MIT. Consulte LICENSE.
