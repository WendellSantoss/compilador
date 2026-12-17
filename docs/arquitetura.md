# Arquitetura do compilador Lusitano

O projeto implementa um pipeline clássico de compilação para uma linguagem de alto nível pequena. As fases são desacopladas e trocam estruturas explícitas.

## Pipeline

1. Lexer: transforma caracteres em tokens com tipo, lexema, literal, linha e coluna.
2. Parser: consome tokens e constrói uma árvore sintática abstrata.
3. Otimizador opcional: realiza dobra de constantes em expressões literais.
4. Analisador semântico: valida declarações, atribuições, referências e escopos.
5. Gerador de bytecode: emite instruções de pilha e endereços de salto.
6. Máquina virtual: executa o bytecode com contador de programa e limite de instruções.

## Contratos entre módulos

- O lexer sempre encerra a sequência com o token FIM.
- O parser não depende do texto-fonte original após receber tokens.
- A AST representa a estrutura do programa sem executar operações.
- A análise semântica ocorre antes da geração do bytecode.
- Saltos no bytecode usam índices absolutos de instruções.
- A VM interrompe a execução ao encontrar FIM ou exceder o limite configurado.

## Decisões de projeto

A descida recursiva foi escolhida pela legibilidade e correspondência direta com a gramática. A VM de pilha reduz a complexidade da emissão de expressões: os operandos são empilhados e o operador consome os valores. O controle de fluxo é traduzido em saltos condicionais e incondicionais.

## Limitações conhecidas

A linguagem ainda não possui funções, arrays, módulos, classes, sistema de tipos estático completo ou geração de código nativo. O otimizador faz dobra local de constantes e não realiza análise global de fluxo. A VM usa um ambiente de variáveis simplificado; por isso, sombreamento de nomes entre escopos está desabilitado.
