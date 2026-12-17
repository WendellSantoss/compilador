# Máquina virtual do Lusitano

## Modelo de execução

A VM é uma máquina de pilha interpretada. Seu estado de execução contém:

- **Contador de programa (PC):** índice da próxima instrução.
- **Pilha de operandos:** armazena valores intermediários de expressões e argumentos.
- **Ambiente global:** mantém variáveis declaradas no fluxo principal.
- **Tabela de funções:** associa identificadores a parâmetros e endereços de entrada.
- **Pilha de quadros:** preserva endereço de retorno, ambiente anterior e base da pilha para chamadas aninhadas e recursivas.

## Ciclo de interpretação

A cada iteração, a VM busca a instrução no endereço indicado pelo PC, interpreta o opcode e atualiza pilha, ambiente ou contador. Instruções aritméticas consomem dois operandos e empilham um resultado. Instruções de salto alteram o PC diretamente. A instrução FIM encerra o programa.

## Chamadas

A instrução CHAMAR retira os argumentos da pilha na ordem correta, cria um ambiente local com os parâmetros e salva o contexto chamador. RETORNAR retira o valor de retorno, restaura o ambiente anterior e o endereço de continuação, limpa operandos temporários da chamada e empilha o resultado.

A tabela de funções é identificada antes do início do fluxo principal, permitindo que chamadas utilizem funções declaradas posteriormente no arquivo.

## Segurança operacional

A VM recebe um limite máximo de instruções por execução. Esse limite interrompe laços infinitos e recursão sem término. A pilha verifica tentativas de leitura sem operandos. A VM também converte divisão por zero e incompatibilidades de operandos em erros de execução da linguagem.

## Conjunto de instruções

| Opcode | Efeito |
|---|---|
| CONSTANTE | Empilha um valor literal |
| CARREGAR | Lê variável do ambiente atual ou global |
| ARMAZENAR | Retira valor e grava variável |
| ESCREVER | Envia valor para a função de saída |
| DESCARTAR | Remove o topo da pilha |
| NEGAR / NAO | Aplica operador unário |
| SOMAR / SUBTRAIR | Executa operação aritmética |
| MULTIPLICAR / DIVIDIR | Executa operação aritmética |
| IGUAL / DIFERENTE | Compara igualdade |
| MENOR / MENOR_IGUAL | Compara ordem |
| MAIOR / MAIOR_IGUAL | Compara ordem |
| E / OU | Executa operação lógica |
| SALTO | Salto incondicional |
| SALTO_SE_FALSO | Salto condicionado |
| DEFINIR_FUNCAO | Registra metadados de função |
| CHAMAR | Inicia quadro de chamada |
| RETORNAR | Restaura o quadro chamador |
| FIM | Finaliza a execução |

## Limitações

Não há coletor de lixo próprio, closures, captura de variáveis, serialização de bytecode ou verificador independente de bytecode. A VM executa código produzido pelo compilador do projeto e não deve ser considerada um ambiente isolado para código não confiável.
