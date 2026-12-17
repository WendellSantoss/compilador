# Funções da linguagem Lusitano

## Declaração

    funcao nome(parametro1, parametro2) {
        retorne expressao;
    }

Funções são declaradas no escopo superior do programa. Os parâmetros recebem os argumentos por posição e ficam disponíveis no ambiente local da chamada.

## Chamada

    funcao soma(a, b) {
        retorne a + b;
    }
    variavel resultado = soma(10, 20);
    escreva(resultado);

A quantidade de argumentos é verificada durante a análise semântica.

## Recursão

A máquina virtual mantém uma pilha de quadros de chamada. Cada quadro registra o endereço de retorno, o ambiente local anterior e a base da pilha de operandos. Isso permite chamadas recursivas e isolamento dos parâmetros locais.

## Retorno

A instrução retorne encerra a chamada atual e devolve um valor. Uma função que alcança o final sem executar retorne devolve nulo.

## Restrições atuais

As funções são declaradas no nível superior e não são valores de primeira classe. Closures, funções anônimas, parâmetros nomeados, valores padrão e tipagem estática de assinaturas ainda não fazem parte da linguagem.
