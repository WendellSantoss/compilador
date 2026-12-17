# Arquitetura interna do compilador Lusitano

## Pipeline de compilação

O compilador é organizado em fases sequenciais e independentes:

1. **Análise léxica:** converte caracteres em tokens tipados, preservando lexema, literal e posição.
2. **Análise sintática:** aplica descida recursiva e constrói nós da AST conforme a gramática.
3. **Otimização opcional:** simplifica expressões constantes sem alterar operações que poderiam gerar erro, como divisão por zero.
4. **Análise semântica:** verifica declarações, referências, escopos, assinaturas e contexto de retorno.
5. **Geração de bytecode:** traduz comandos em instruções de pilha, saltos e chamadas.
6. **Execução:** a máquina virtual interpreta as instruções com contador de programa, pilha de operandos e ambientes.

## Fronteiras entre componentes

| Componente | Entrada | Saída |
|---|---|---|
| Lexer | Texto-fonte | Lista de tokens terminada em FIM |
| Parser | Lista de tokens | AST |
| Otimizador | AST | AST simplificada |
| Analisador semântico | AST | Confirmação ou erro semântico |
| Gerador de bytecode | AST validada | Lista de instruções |
| Máquina virtual | Bytecode | Efeitos de execução e ambiente global |

## Funções e chamadas

Uma declaração de função é convertida em uma região de bytecode. Um salto evita executar o corpo durante o fluxo principal. A instrução de metadados registra nome, parâmetros e endereço de entrada. A chamada avalia os argumentos, cria um quadro local e transfere o contador de programa para o corpo. O retorno restaura o endereço e o ambiente anteriores e coloca o resultado na pilha de operandos.

## Decisões de implementação

A descida recursiva foi escolhida por manter relação direta entre gramática e parser. A AST desacopla a sintaxe concreta da geração de código. A VM de pilha simplifica a emissão de expressões e permite observar claramente o consumo e a produção de operandos.

## Limitações arquiteturais

A implementação não possui closures, captura de variáveis externas, funções como valores, módulos ou geração de código nativo. O ambiente local das funções é isolado e não implementa resolução léxica de variáveis globais. O otimizador realiza dobra de constantes, sem análise global de fluxo.
