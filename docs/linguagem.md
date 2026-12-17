# Especificação da linguagem Lusitano

## Características léxicas

A linguagem utiliza palavras-chave em português. Identificadores começam com letra ou sublinhado e podem conter letras, números e sublinhados. Números inteiros e decimais usam ponto. Textos são delimitados por aspas duplas. Comentários de linha começam com `#`.

Escapes suportados em textos: `\\n`, `\\t`, `\\\"` e `\\\\`.

## Palavras reservadas

`variavel`, `escreva`, `verdadeiro`, `falso`, `nulo`, `se`, `senao`, `enquanto`, `e`, `ou`, `nao`, `funcao`, `retorne`.

## Declarações e controle de fluxo

```lusitano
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
```

## Funções

```lusitano
funcao soma(a, b) {
    retorne a + b;
}
escreva(soma(3, 4));
```

Funções aceitam parâmetros posicionais e retornam um valor com `retorne`. A ausência de retorno explícito produz `nulo`. Chamadas recursivas são suportadas.

## Escopos e ambientes

Blocos delimitados por chaves criam escopos léxicos. Os parâmetros e variáveis locais de uma função pertencem ao ambiente da chamada. A implementação não permite sombrear variáveis já declaradas em escopos visíveis. Funções são declaradas no nível superior e não capturam variáveis externas.

## Operadores e precedência

Da menor para a maior: `ou`, `e`, igualdade, comparação, adição/subtração, multiplicação/divisão e unários.

## Limitações atuais

Não há arrays, classes, módulos, closures, funções anônimas, tipagem estática completa, conversões explícitas, exceções da linguagem ou geração de código nativo.
