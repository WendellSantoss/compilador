# Máquina virtual do Lusitano

## Modelo de execução

O Lusitano utiliza uma máquina virtual baseada em pilha. O bytecode é uma sequência de instruções; cada instrução pode consumir valores da pilha, produzir resultados, acessar ambientes de variáveis ou alterar o contador de programa.

O estado de execução é composto por:

- **Contador de programa (PC):** índice da próxima instrução.
- **Pilha de operandos:** valores temporários usados por expressões e chamadas.
- **Ambiente de variáveis:** associa nomes aos valores disponíveis no contexto atual.
- **Tabela de funções:** associa cada função aos parâmetros e ao endereço inicial do seu corpo.
- **Pilha de quadros:** preserva o endereço de retorno, o ambiente anterior e a base da pilha em cada chamada.
- **Contador de instruções:** limita o trabalho realizado por uma execução.

## Ciclo de instrução

A máquina lê a instrução apontada pelo PC, executa sua operação e avança para a próxima posição. Instruções de salto substituem o PC pelo destino indicado. Chamadas e retornos também alteram o fluxo para transferir o controle entre o chamador e a função.

O limite de instruções evita que um programa com laço infinito consuma execução indefinidamente. Ele também limita o trabalho total de chamadas recursivas.

## Operações

| Grupo | Instruções | Responsabilidade |
|---|---|---|
| Dados | CONSTANTE, CARREGAR, ARMAZENAR | Manipulação de valores e variáveis |
| Pilha | DESCARTAR | Remoção de resultado temporário |
| Aritmética | SOMAR, SUBTRAIR, MULTIPLICAR, DIVIDIR, NEGAR | Cálculos numéricos |
| Comparação | IGUAL, DIFERENTE, MENOR, MENOR_IGUAL, MAIOR, MAIOR_IGUAL | Comparações |
| Lógica | NAO, CONVERTER_BOOL, E, OU | Operações booleanas |
| Controle | SALTO, SALTO_SE_FALSO, SALTO_SE_VERDADEIRO | Desvios condicionais e incondicionais |
| Funções | DEFINIR_FUNCAO, CHAMAR, RETORNAR | Registro, chamada e retorno |
| Saída | ESCREVER | Emissão de valores |
| Encerramento | FIM | Finalização do programa |

## Avaliação de curto-circuito

Os operadores e e ou usam desvios condicionais em vez de avaliar obrigatoriamente os dois operandos.

- Em falso e expressão, a expressão à direita não é executada.
- Em verdadeiro ou expressão, a expressão à direita não é executada.
- Nos demais casos, o segundo operando é avaliado e convertido para booleano.

Esse comportamento é importante porque expressões podem chamar funções e produzir efeitos observáveis, como saída no terminal. O curto-circuito evita efeitos colaterais que não deveriam ocorrer.

Exemplo:

```lusitano
funcao registrar() {
    escreva("esta mensagem não será exibida");
    retorne verdadeiro;
}

escreva(falso e registrar());
escreva(verdadeiro ou registrar());
```

Saída:

```text
falso
verdadeiro
```

## Chamadas de função

Ao executar CHAMAR, a VM remove os argumentos da pilha na ordem correta, registra o contexto chamador e cria um ambiente local para os parâmetros. O PC passa ao corpo da função. Em RETORNAR, o valor de retorno é preservado, o ambiente anterior é restaurado e a execução continua após a chamada.

O desenho atual não implementa closures ou captura de variáveis externas. Os parâmetros e declarações locais pertencem ao ambiente da chamada.

## Rastreamento

A opção --rastrear exibe o PC, a instrução e o estado da pilha antes da execução de cada instrução. É um recurso de inspeção do fluxo de bytecode, não um depurador interativo com pontos de interrupção.

## Limitações

A VM ainda não possui serialização e validação formal de bytecode, coleta de lixo, tipos de valores definidos pela linguagem, tratamento de exceções escrito em Lusitano ou backend de código nativo. O bytecode é uma representação interna do compilador e não deve ser considerado um formato estável entre versões.
