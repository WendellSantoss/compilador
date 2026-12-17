# Arquitetura

O Lusitano organiza o compilador em etapas independentes. O lexer converte texto em tokens; o parser valida a gramática e constrói a AST; a análise semântica valida identificadores; o gerador produz bytecode; a máquina virtual executa as instruções.

## Contratos

- A lista de tokens termina com `FIM`.
- O parser consome tokens e não depende do texto original.
- A AST contém apenas estruturas sintáticas.
- A análise semântica ocorre antes da geração de código.
- A VM valida a pilha e reporta falhas de execução.

## Decisões

A descida recursiva foi escolhida pela clareza didática. A VM de pilha permite emitir expressões em pós-ordem: operandos são empilhados e operadores consomem os valores necessários.

## Limitações atuais

Não há ainda funções, blocos, condicionais, laços, sistema de tipos estático completo, otimizações, depurador, recuperação de erros ou serialização de bytecode.
