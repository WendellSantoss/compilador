<div align="center">

# LUSITANO

### Uma linguagem de programação em português. Um compilador construído do zero.

<p>
<a href="https://github.com/WendellSantoss/compilador/actions/workflows/testes.yml"><img src="https://github.com/WendellSantoss/compilador/actions/workflows/testes.yml/badge.svg?branch=main" alt="Integração contínua"></a>
<img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
<img src="https://img.shields.io/badge/Versão-0.1.0-475569?style=flat-square" alt="Versão 0.1.0">
<img src="https://img.shields.io/badge/Linguagem-Lusitano-0F766E?style=flat-square" alt="Lusitano">
<img src="https://img.shields.io/badge/Licença-MIT-64748B?style=flat-square" alt="MIT">
</p>

**Lexer · Parser · AST · Semântica · Otimização · Bytecode · Máquina virtual**

[Visão geral](#visao-geral) · [Início rápido](#inicio-rapido) · [Linguagem](#a-linguagem-lusitano) · [Arquitetura](#arquitetura) · [Documentação](#documentacao)

</div>

---

## Sobre o projeto

**Lusitano** é uma linguagem de programação autoral, com sintaxe inspirada no português, acompanhada por um compilador educacional desenvolvido em Python.

O projeto explora, de forma prática e modular, como um programa é processado: desde a leitura dos caracteres do código-fonte até a execução das instruções produzidas pelo compilador. O repositório implementa os principais componentes de um pipeline de compilação, sem delegar todo o processamento a uma ferramenta externa.

**O que o projeto reúne:**

- análise léxica com identificação de tokens e posições;
- análise sintática por descida recursiva;
- construção de árvore sintática abstrata (AST);
- análise semântica e controle de escopos;
- otimização por dobra de constantes;
- geração de bytecode;
- máquina virtual baseada em pilha;
- variáveis, expressões e estruturas de controle;
- funções, parâmetros, retorno e recursão;
- avaliação lógica com curto-circuito;
- interface de linha de comando;
- testes automatizados e integração contínua.

> **Estado:** projeto educacional em evolução. Os recursos descritos como implementados correspondem ao código desta linha de desenvolvimento. Consulte as limitações e o roadmap antes de assumir que a linguagem oferece recursos de um ambiente de produção.

## Sumário

- [Visão geral](#visao-geral)
- [Destaques](#destaques)
- [Pipeline de compilação](#pipeline-de-compilacao)
- [Início rápido](#inicio-rapido)
- [A linguagem Lusitano](#a-linguagem-lusitano)
- [Interface de linha de comando](#interface-de-linha-de-comando)
- [Exemplos disponíveis](#exemplos-disponiveis)
- [Arquitetura](#arquitetura)
- [Estrutura do repositório](#estrutura-do-repositorio)
- [Testes e qualidade](#testes-e-qualidade)
- [Integração contínua](#integracao-continua)
- [Documentação](#documentacao)
- [Decisões de projeto](#decisoes-de-projeto)
- [Limitações conhecidas](#limitacoes-conhecidas)
- [Roadmap](#roadmap)
- [Como contribuir](#como-contribuir)
- [Licença e autor](#licenca-e-autor)

## Visão geral

O compilador recebe um arquivo de extensão <code>.lus</code>, processa seu conteúdo em etapas e produz uma sequência de instruções para a máquina virtual do projeto.

| Camada | Responsabilidade | Resultado |
|---|---|---|
| Código-fonte | Programa escrito em Lusitano | Texto de entrada |
| Lexer | Reconhecer palavras, símbolos e literais | Tokens posicionados |
| Parser | Verificar a estrutura gramatical | AST |
| Semântica | Validar declarações, referências e contextos | Programa validado |
| Otimizador | Simplificar expressões constantes | AST otimizada |
| Bytecode | Traduzir a AST para instruções | Código intermediário |
| Máquina virtual | Interpretar as instruções | Execução do programa |

### Objetivos técnicos

1. **Didática:** tornar visíveis as etapas que normalmente ficam escondidas em compiladores maiores.
2. **Modularidade:** separar lexer, parser, semântica, geração de código e execução.
3. **Rastreabilidade:** preservar posições de linha e coluna para apoiar diagnósticos.
4. **Testabilidade:** validar o comportamento dos componentes com testes automatizados.
5. **Evolução controlada:** documentar recursos concluídos, restrições e funcionalidades planejadas.

## Destaques

<table>
<tr><td width="50%"><h3>01 · Linguagem própria</h3>Palavras reservadas em português, arquivos <code>.lus</code>, variáveis, expressões, decisões, repetição e funções.</td><td width="50%"><h3>02 · Compilador modular</h3>Lexer, parser, AST, análise semântica, otimizador e gerador de bytecode separados.</td></tr>
<tr><td width="50%"><h3>03 · Máquina virtual</h3>Execução por pilha de operandos, ambientes de variáveis e quadros de chamadas.</td><td width="50%"><h3>04 · Fluxo de controle</h3>Condicionais, laços, saltos e operadores lógicos com avaliação de curto-circuito.</td></tr>
<tr><td width="50%"><h3>05 · Inspeção</h3>Exibição de tokens, bytecode e rastreamento da execução pelo terminal.</td><td width="50%"><h3>06 · Qualidade</h3>Testes com unittest e integração contínua para Python 3.11, 3.12 e 3.13.</td></tr>
</table>

## Pipeline de compilação

~~~mermaid
flowchart TD
    A["Código-fonte .lus"] --> B["Análise léxica"]
    B --> C["Fluxo de tokens"]
    C --> D["Análise sintática"]
    D --> E["Árvore sintática abstrata"]
    E --> F["Otimização opcional"]
    F --> G["Análise semântica"]
    G --> H["Geração de bytecode"]
    H --> I["Máquina virtual"]
    I --> J["Saída do programa"]
    B -. "Erro léxico" .-> X["Diagnóstico"]
    D -. "Erro sintático" .-> X
    G -. "Erro semântico" .-> X
~~~

### Etapas em detalhe

1. **Código-fonte:** contém declarações, expressões, comandos e estruturas de controle.
2. **Análise léxica:** percorre o texto e reconhece identificadores, palavras reservadas, operadores, delimitadores e literais. Os tokens carregam posições.
3. **Análise sintática:** consome os tokens, verifica a organização gramatical e constrói a AST.
4. **AST:** representa a estrutura lógica do programa sem depender de espaçamento e formatação.
5. **Otimização:** quando solicitada, aplica dobra de constantes em expressões calculáveis durante a compilação.
6. **Análise semântica:** verifica declarações, referências, nomes de funções, quantidade de argumentos e contexto de retorno.
7. **Geração de bytecode:** traduz a AST validada em instruções para a VM.
8. **Execução:** interpreta as instruções, manipula a pilha, gerencia ambientes e realiza chamadas.

## Início rápido

### Requisitos

| Ferramenta | Requisito |
|---|---|
| Python | 3.11 ou superior |
| Git | Versão compatível com clone e checkout |
| Terminal | PowerShell, Prompt de Comando, Bash ou equivalente |
| Sistema operacional | Windows, Linux ou macOS |

O projeto não declara dependências externas de execução. O empacotamento utiliza setuptools, conforme definido em <code>pyproject.toml</code>.

### 1. Clonar o repositório

~~~bash
git clone https://github.com/WendellSantoss/compilador.git
cd compilador
~~~

### 2. Criar um ambiente virtual

**Windows — PowerShell**

~~~powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
~~~

**Linux ou macOS**

~~~bash
python3 -m venv .venv
source .venv/bin/activate
~~~

### 3. Instalar o projeto

~~~bash
python -m pip install --upgrade pip
python -m pip install -e .
~~~

A instalação em modo editável permite trabalhar no código-fonte sem reinstalar o pacote a cada alteração. Após a instalação, a CLI também pode ser chamada pelo comando <code>lusitano</code>.

### 4. Criar o primeiro programa

Crie um arquivo chamado <code>ola.lus</code>:

~~~lusitano
variavel nome = "Lusitano";

escreva("Olá, " + nome + "!");
~~~

Execute pelo módulo Python:

~~~bash
python -m lusitano ola.lus
~~~

Ou pelo comando instalado:

~~~bash
lusitano ola.lus
~~~

Saída esperada:

~~~text
Olá, Lusitano!
~~~

## A linguagem Lusitano

A linguagem utiliza palavras reservadas em português e uma sintaxe enxuta. Os exemplos desta seção demonstram construções presentes na implementação.

### Estrutura de um programa

Um programa é formado por declarações e comandos. Instruções simples terminam com ponto e vírgula; blocos utilizam chaves.

~~~lusitano
variavel projeto = "Lusitano";
variavel versao = 1;

escreva(projeto);
escreva(versao);
~~~

### Variáveis e valores

A declaração utiliza <code>variavel</code>. O valor inicial pode ser uma expressão.

~~~lusitano
variavel quantidade = 10;
variavel preco = 19.90;
variavel descricao = "Compilador educacional";
variavel ativo = verdadeiro;
variavel indisponivel = falso;
variavel resultado = nulo;

quantidade = quantidade + 5;

escreva(quantidade);
escreva(preco);
escreva(descricao);
escreva(ativo);
~~~

| Categoria | Exemplo |
|---|---|
| Inteiro | <code>42</code> |
| Decimal | <code>3.14</code> |
| Texto | <code>"Olá"</code> |
| Booleano verdadeiro | <code>verdadeiro</code> |
| Booleano falso | <code>falso</code> |
| Ausência de valor | <code>nulo</code> |

A linguagem ainda não possui um sistema de tipos estático completo. As operações disponíveis são verificadas durante a execução quando necessário.

### Operadores

| Categoria | Operadores | Descrição |
|---|---|---|
| Aritméticos | <code>+</code>, <code>-</code>, <code>*</code>, <code>/</code> | Cálculos |
| Igualdade | <code>==</code>, <code>!=</code> | Igualdade e diferença |
| Relacionais | <code>&lt;</code>, <code>&lt;=</code>, <code>&gt;</code>, <code>&gt;=</code> | Comparação de ordem |
| Lógicos | <code>e</code>, <code>ou</code>, <code>nao</code> | Operações booleanas |

Precedência, da menor para a maior:

1. <code>ou</code>;
2. <code>e</code>;
3. igualdade;
4. comparação;
5. adição e subtração;
6. multiplicação e divisão;
7. operadores unários.

~~~lusitano
variavel resultado = (10 + 2) * 3;
variavel aprovado = resultado >= 30 e verdadeiro;

escreva(resultado);
escreva(aprovado);
~~~

### Condicionais

A estrutura <code>se</code> executa um bloco quando a condição é verdadeira. A alternativa <code>senao</code> é opcional.

~~~lusitano
variavel nota = 8;

se (nota >= 7) {
    escreva("Aprovado");
} senao {
    escreva("Não aprovado");
}
~~~

### Laços de repetição

A estrutura <code>enquanto</code> repete o bloco enquanto a condição permanecer verdadeira.

~~~lusitano
variavel contador = 1;

enquanto (contador <= 5) {
    escreva(contador);
    contador = contador + 1;
}
~~~

A condição é reavaliada a cada iteração. O limite de instruções da VM funciona como proteção operacional para execuções que não terminam.

### Funções

Funções são declaradas com <code>funcao</code>, recebem parâmetros posicionais e podem devolver resultados com <code>retorne</code>.

~~~lusitano
funcao calcular_area(base, altura) {
    retorne base * altura;
}

variavel area = calcular_area(12, 8);
escreva(area);
~~~

Recursos disponíveis:

- declaração de funções no escopo superior;
- parâmetros posicionais;
- chamadas com argumentos;
- validação da quantidade de argumentos;
- retorno de valores;
- chamadas recursivas;
- ambientes locais por chamada;
- retorno de <code>nulo</code> quando a função termina sem retorno explícito.

### Recursão

A máquina virtual mantém quadros de chamada para preservar o contexto de cada invocação.

~~~lusitano
funcao fatorial(n) {
    se (n <= 1) {
        retorne 1;
    }

    retorne n * fatorial(n - 1);
}

escreva(fatorial(5));
~~~

Saída:

~~~text
120
~~~

### Curto-circuito lógico

Os operadores <code>e</code> e <code>ou</code> utilizam avaliação de curto-circuito: o segundo operando só é avaliado quando necessário para determinar o resultado.

~~~lusitano
funcao registrar() {
    escreva("Esta mensagem não será exibida");
    retorne verdadeiro;
}

escreva(falso e registrar());
escreva(verdadeiro ou registrar());
~~~

Saída:

~~~text
falso
verdadeiro
~~~

No primeiro caso, o operando direito não é executado porque o resultado já é falso. No segundo, ele também é dispensado porque o resultado já é verdadeiro. Quando necessário, o segundo operando é avaliado e convertido para booleano.

### Comentários

Comentários de linha começam com <code>#</code>.

~~~lusitano
# Este é um comentário.
variavel total = 100; # Comentário após uma instrução.
escreva(total);
~~~

## Interface de linha de comando

A CLI permite compilar, inspecionar e executar arquivos Lusitano.

### Uso básico

~~~bash
python -m lusitano caminho/para/programa.lus
~~~

Após a instalação:

~~~bash
lusitano caminho/para/programa.lus
~~~

### Opções disponíveis

| Opção | Comportamento |
|---|---|
| <code>--tokens</code> | Exibe tokens, tipos, lexemas e posições |
| <code>--bytecode</code> | Exibe as instruções produzidas |
| <code>--somente-compilar</code> | Compila sem iniciar a execução |
| <code>--otimizar</code> | Ativa a dobra de constantes |
| <code>--rastrear</code> | Exibe instruções e estado da pilha durante a execução |
| <code>--limite N</code> | Define o limite máximo de instruções |

### Inspecionar tokens

~~~bash
python -m lusitano exemplos/ola.lus --tokens
~~~

A saída apresenta posição, tipo e lexema de cada token.

### Inspecionar bytecode

~~~bash
python -m lusitano exemplos/funcoes.lus --bytecode
~~~

Exibe a sequência de instruções gerada pelo compilador.

### Compilar sem executar

~~~bash
python -m lusitano exemplos/controle_fluxo.lus --somente-compilar
~~~

Útil para verificar a compilação sem produzir os efeitos da execução.

### Ativar otimização

~~~bash
python -m lusitano exemplos/expressoes.lus --otimizar
~~~

Aplica a otimização por dobra de constantes. Não representa um otimizador global de fluxo de dados.

### Rastrear a execução

~~~bash
python -m lusitano exemplos/funcoes.lus --rastrear
~~~

Permite observar contador de programa, instrução atual e pilha de operandos.

### Definir limite de instruções

~~~bash
python -m lusitano exemplos/controle_fluxo.lus --limite 10000
~~~

O limite padrão é de 1.000.000 de instruções.

### Combinar opções

~~~bash
python -m lusitano exemplos/funcoes.lus --tokens --bytecode --otimizar --rastrear --limite 10000
~~~

## Exemplos disponíveis

O diretório <code>exemplos/</code> contém programas pequenos que demonstram recursos da linguagem.

| Arquivo | Conteúdo |
|---|---|
| <code>ola.lus</code> | Primeiro programa, texto e saída |
| <code>expressoes.lus</code> | Expressões aritméticas, precedência e comparações |
| <code>controle_fluxo.lus</code> | Condicionais e repetição |
| <code>funcoes.lus</code> | Funções, parâmetros, retorno e recursão |

Execute os exemplos individualmente:

~~~bash
python -m lusitano exemplos/ola.lus
python -m lusitano exemplos/expressoes.lus
python -m lusitano exemplos/controle_fluxo.lus
python -m lusitano exemplos/funcoes.lus
~~~

Os mesmos comandos são utilizados pelo workflow de integração contínua.

## Arquitetura

A implementação está dividida em módulos Python com responsabilidades específicas. Essa organização facilita a manutenção e permite acompanhar o caminho percorrido pelo programa.

### Responsabilidade dos módulos

| Módulo | Responsabilidade |
|---|---|
| <code>tokens.py</code> | Tipos de tokens e classes de erro |
| <code>lexer.py</code> | Leitura do texto e análise léxica |
| <code>ast.py</code> | Estruturas da árvore sintática abstrata |
| <code>parser.py</code> | Análise sintática e construção da AST |
| <code>semantica.py</code> | Verificações semânticas e escopos |
| <code>otimizador.py</code> | Dobra de constantes |
| <code>bytecode.py</code> | Geração das instruções intermediárias |
| <code>vm.py</code> | Máquina virtual e execução |
| <code>compilador.py</code> | Coordenação das etapas de compilação |
| <code>__main__.py</code> | Interface de linha de comando |

### Árvore sintática abstrata

A AST (Abstract Syntax Tree) representa o programa por estruturas que descrevem declarações, comandos e expressões. Ela separa a estrutura lógica dos detalhes textuais do arquivo original.

Entre as construções representadas estão:

- literais e variáveis;
- expressões unárias e binárias;
- agrupamentos e chamadas de função;
- declarações e atribuições;
- comandos de escrita;
- blocos;
- condicionais e laços;
- declarações de funções;
- instruções de retorno.

### Geração de bytecode

O bytecode é uma representação intermediária executada pela VM. O gerador traduz expressões em instruções que empilham, recuperam, transformam e consomem valores.

| Grupo | Instruções | Finalidade |
|---|---|---|
| Dados | <code>CONSTANTE</code>, <code>CARREGAR</code>, <code>ARMAZENAR</code> | Manipular valores e variáveis |
| Pilha | <code>DESCARTAR</code> | Remover resultados temporários |
| Aritmética | <code>SOMAR</code>, <code>SUBTRAIR</code>, <code>MULTIPLICAR</code>, <code>DIVIDIR</code>, <code>NEGAR</code> | Executar cálculos |
| Comparação | <code>IGUAL</code>, <code>DIFERENTE</code>, <code>MENOR</code>, <code>MENOR_IGUAL</code>, <code>MAIOR</code>, <code>MAIOR_IGUAL</code> | Comparar operandos |
| Lógica | <code>NAO</code>, <code>CONVERTER_BOOL</code>, <code>E</code>, <code>OU</code> | Avaliar expressões booleanas |
| Controle | <code>SALTO</code>, <code>SALTO_SE_FALSO</code>, <code>SALTO_SE_VERDADEIRO</code> | Alterar o fluxo |
| Funções | <code>DEFINIR_FUNCAO</code>, <code>CHAMAR</code>, <code>RETORNAR</code> | Gerenciar chamadas e retornos |
| Saída | <code>ESCREVER</code> | Enviar valor à saída |
| Encerramento | <code>FIM</code> | Finalizar o programa |

### Máquina virtual

A VM utiliza uma pilha de operandos e um contador de programa para interpretar as instruções.

- **Contador de programa (PC):** identifica a próxima instrução.
- **Pilha de operandos:** armazena valores temporários das expressões.
- **Ambiente de variáveis:** mantém valores associados aos nomes disponíveis no contexto.
- **Tabela de funções:** mantém metadados necessários para localizar funções.
- **Pilha de quadros:** preserva endereço de retorno e ambiente anterior nas chamadas.
- **Limite de instruções:** restringe o total de instruções executadas.

#### Ciclo de execução

1. A VM consulta a instrução apontada pelo PC.
2. A instrução é interpretada.
3. Valores são consumidos ou adicionados à pilha.
4. O ambiente pode ser consultado ou atualizado.
5. O PC avança ou recebe um novo destino em instruções de salto.
6. O ciclo continua até o encerramento ou a ocorrência de um erro.

#### Chamadas de função

Ao executar uma chamada, a VM organiza os argumentos, preserva o contexto chamador e cria o ambiente local da função. O PC é direcionado ao corpo da função.

No retorno, o valor produzido é preservado, o ambiente anterior é restaurado e o controle volta para a instrução seguinte à chamada. O modelo suporta recursão, mas ainda não implementa closures ou captura de variáveis externas.

## Estrutura do repositório

~~~text
compilador/
├── .github/
│   └── workflows/
│       └── testes.yml
├── docs/
│   ├── arquitetura.md
│   ├── funcoes.md
│   ├── gramatica.md
│   ├── linguagem.md
│   ├── maquina-virtual.md
│   └── roadmap.md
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
│   ├── test_lexer.py
│   └── test_logica_curto_circuito.py
├── .gitignore
├── LICENSE
├── README.md
└── pyproject.toml
~~~

### Organização por diretório

- <code>lusitano/</code>: implementação do compilador e da máquina virtual.
- <code>testes/</code>: testes automatizados das funcionalidades.
- <code>exemplos/</code>: programas de demonstração.
- <code>docs/</code>: documentação técnica e especificações.
- <code>.github/workflows/</code>: automação de validação contínua.

## Testes e qualidade

Os testes são escritos com <code>unittest</code>, biblioteca incluída na instalação padrão do Python.

### Executar a suíte completa

~~~bash
python -m unittest discover -s testes -v
~~~

### Executar módulos de teste individualmente

~~~bash
python -m unittest testes.test_lexer -v
python -m unittest testes.test_compilador -v
python -m unittest testes.test_controle_fluxo -v
python -m unittest testes.test_funcoes -v
python -m unittest testes.test_logica_curto_circuito -v
~~~

### Cobertura funcional contemplada

A suíte existente verifica, entre outros pontos:

- reconhecimento de tokens;
- compilação de programas;
- execução de expressões;
- controle condicional e repetição;
- declaração e chamada de funções;
- retorno e recursão;
- avaliação de curto-circuito dos operadores lógicos.

Mudanças na gramática, AST, semântica, bytecode ou execução devem vir acompanhadas de testes. Uma funcionalidade não deve ser considerada concluída apenas porque funciona em um exemplo isolado.

## Integração contínua

O workflow do GitHub Actions está definido em <code>.github/workflows/testes.yml</code>. A automação é executada em eventos de push e pull request direcionados à branch principal.

### Matriz de execução

| Ambiente | Versão |
|---|---|
| Python | 3.11 |
| Python | 3.12 |
| Python | 3.13 |
| Sistema de execução | Ubuntu |

### Etapas automatizadas

1. Obter o código do repositório.
2. Configurar a versão correspondente do Python.
3. Instalar o projeto em modo editável.
4. Executar a suíte automatizada.
5. Executar os programas de exemplo.

**[Acompanhar GitHub Actions — histórico de validações](https://github.com/WendellSantoss/compilador/actions)**

O selo no início deste documento acompanha a branch <code>main</code>. A validação de uma alteração em desenvolvimento deve ser conferida na execução associada ao respectivo commit ou pull request.

## Documentação

A documentação complementar está organizada por assunto:

| Documento | Conteúdo |
|---|---|
| [Arquitetura](docs/arquitetura.md) | Pipeline, fronteiras entre componentes e decisões arquiteturais |
| [Gramática](docs/gramatica.md) | Produções formais da linguagem em EBNF |
| [Especificação da linguagem](docs/linguagem.md) | Regras léxicas, palavras reservadas, escopos e limitações |
| [Funções](docs/funcoes.md) | Parâmetros, chamadas, retorno e recursão |
| [Máquina virtual](docs/maquina-virtual.md) | Pilha, contador de programa, instruções e quadros de chamada |
| [Roadmap](docs/roadmap.md) | Funcionalidades implementadas e próximas entregas |

## Decisões de projeto

### Parser por descida recursiva

A descida recursiva mantém relação direta entre as regras gramaticais e os métodos que as reconhecem. Para uma linguagem educacional, essa abordagem favorece a leitura e o entendimento do parser.

### AST como representação intermediária

A AST separa a estrutura lógica do programa da representação textual. Isso reduz o acoplamento entre análise sintática, análise semântica e geração de bytecode.

### Máquina virtual baseada em pilha

O modelo de pilha simplifica a geração de instruções para expressões. Cada operação recebe operandos da pilha e coloca o resultado de volta, tornando o fluxo observável.

### Bytecode independente da sintaxe

A máquina virtual não precisa conhecer palavras reservadas ou regras gramaticais. Ela recebe instruções produzidas pelo compilador, separando tradução e execução.

### Testes como critério de evolução

Mudanças na linguagem precisam atualizar implementação, testes, exemplos e documentação. Essa regra reduz divergências entre o comportamento real e a especificação escrita.

## Limitações conhecidas

O Lusitano é um projeto educacional em evolução. A implementação atual não pretende oferecer todos os recursos de linguagens e compiladores de produção.

Limitações conhecidas:

- ausência de sistema de tipos estático completo;
- ausência de arrays e estruturas de dados compostas;
- ausência de classes, módulos e orientação a objetos;
- ausência de closures e captura de variáveis externas;
- funções não são valores de primeira classe;
- funções são declaradas no escopo superior;
- ambientes locais de funções não implementam resolução léxica completa de variáveis externas;
- ausência de tratamento de exceções definido pela linguagem;
- recuperação sintática ainda limitada;
- ausência de depurador interativo com breakpoints;
- ausência de serialização e verificação formal de bytecode;
- otimização restrita à dobra de constantes;
- ausência de backend para geração de código nativo.

Essas restrições devem ser consideradas ao escrever programas e planejar novas funcionalidades.

## Roadmap

O roadmap separa entregas presentes na implementação de funcionalidades que ainda exigem projeto, desenvolvimento e validação.

### Implementado

- [x] Lexer com identificação de tokens e posições.
- [x] Parser por descida recursiva.
- [x] Árvore sintática abstrata.
- [x] Análise semântica básica.
- [x] Declarações, variáveis e atribuições.
- [x] Expressões aritméticas e relacionais.
- [x] Condicionais e laços de repetição.
- [x] Escopos de bloco.
- [x] Funções e parâmetros posicionais.
- [x] Retorno de valores e recursão.
- [x] Máquina virtual baseada em pilha.
- [x] Geração de bytecode.
- [x] Otimização por dobra de constantes.
- [x] Interface de linha de comando.
- [x] Rastreamento de execução.
- [x] Avaliação lógica com curto-circuito.
- [x] Exemplos executáveis.
- [x] Testes automatizados.
- [x] Integração contínua para Python 3.11, 3.12 e 3.13.
- [x] Documentação técnica por componente.

### Próximas evoluções

- [ ] Sistema de tipos estático com regras explícitas.
- [ ] Anotações de tipo em variáveis, parâmetros e retornos.
- [ ] Arrays e estruturas de dados.
- [ ] Resolução de nomes por identificadores internos.
- [ ] Regras completas de escopo e acesso a variáveis externas.
- [ ] Diagnósticos sintáticos com recuperação e contexto do código.
- [ ] Depurador interativo com breakpoints.
- [ ] Inspeção de variáveis e quadros de chamada durante a depuração.
- [ ] Verificador de bytecode antes da execução.
- [ ] Serialização versionada de bytecode.
- [ ] Otimizações de fluxo e eliminação de código morto.
- [ ] Backend de geração de código nativo.

### Critério de conclusão

Uma funcionalidade só deverá ser marcada como concluída quando apresentar:

1. especificação documentada;
2. implementação integrada ao pipeline;
3. testes automatizados;
4. exemplo executável;
5. documentação atualizada;
6. validação pela integração contínua.

O [roadmap detalhado](docs/roadmap.md) mantém o acompanhamento técnico das entregas.

## Como contribuir

Contribuições são bem-vindas por meio de issues e pull requests.

### Fluxo recomendado

1. Consulte as issues abertas e o roadmap.
2. Escolha uma tarefa ou descreva uma proposta.
3. Crie uma branch específica para a alteração.
4. Implemente a funcionalidade mantendo a separação entre os módulos.
5. Adicione ou atualize testes automatizados.
6. Atualize exemplos e documentação quando o comportamento da linguagem mudar.
7. Execute a suíte localmente.
8. Abra um pull request com descrição objetiva.

### Padrões para alterações

- Mantenha em português os nomes e as mensagens que fazem parte da experiência da linguagem.
- Evite concentrar regras de diferentes fases em um único módulo.
- Preserve diagnósticos de linha e coluna sempre que possível.
- Não altere a gramática sem atualizar a documentação correspondente.
- Não marque recursos como concluídos antes de implementar e testar o comportamento.
- Inclua testes para caminhos de sucesso e situações de erro.
- Descreva limitações introduzidas ou ainda existentes.

### Validações antes do pull request

~~~bash
python -m unittest discover -s testes -v

python -m lusitano exemplos/ola.lus
python -m lusitano exemplos/expressoes.lus
python -m lusitano exemplos/controle_fluxo.lus
python -m lusitano exemplos/funcoes.lus
~~~

### Relatar problemas

Ao abrir uma issue, informe:

- descrição do problema;
- versão do Python;
- sistema operacional;
- trecho mínimo que reproduz o comportamento;
- comando executado;
- resultado esperado;
- resultado observado.

Não inclua credenciais ou informações sensíveis em exemplos de código e logs.

## Licença e autor

Este projeto é distribuído sob os termos da licença **MIT**. Consulte o arquivo [LICENSE](LICENSE) para obter o texto integral e as condições de uso, cópia, modificação e distribuição.

**Wendell dos Santos**

Projeto desenvolvido como estudo prático de construção de linguagens de programação, compiladores, análise sintática e semântica, geração de código intermediário e máquinas virtuais.

- GitHub: [@WendellSantoss](https://github.com/WendellSantoss)
- Repositório: [WendellSantoss/compilador](https://github.com/WendellSantoss/compilador)

---

<div align="center">

**LUSITANO**

<sub>Uma linguagem própria. Um compilador construído etapa por etapa.</sub>

</div>
