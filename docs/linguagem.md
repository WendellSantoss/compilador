# Especificação da linguagem Lusitano

A linguagem usa palavras-chave em português. Identificadores iniciam com letra ou sublinhado. Números inteiros e decimais usam ponto. Textos usam aspas duplas e aceitam escapes de nova linha, tabulação, aspas e barra invertida. Comentários começam com #.

## Palavras reservadas
variavel, escreva, verdadeiro, falso, nulo, se, senao, enquanto, e, ou, nao.

## Exemplo completo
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

Blocos criam escopos. Atribuições modificam variáveis declaradas em escopos visíveis. A precedência dos operadores é: ou, e, igualdade, comparação, adição, multiplicação e unários.

## Limitações
Ainda não há funções, arrays, classes, módulos, exceções na linguagem, inferência estática completa ou geração de código nativo.
