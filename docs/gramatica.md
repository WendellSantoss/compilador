# Gramática da linguagem

```ebnf
programa = { declaracao } ;
declaracao = variavel | escrita | atribuicao | expressao_stmt ;
variavel = "variavel" IDENTIFICADOR [ "=" expressao ] ";" ;
escrita = "escreva" "(" expressao ")" ";" ;
atribuicao = IDENTIFICADOR "=" expressao ";" ;
expressao = logica_ou ;
logica_ou = logica_e { "ou" logica_e } ;
logica_e = igualdade { "e" igualdade } ;
igualdade = comparacao { ("==" | "!=") comparacao } ;
comparacao = termo { ("<" | "<=" | ">" | ">=") termo } ;
termo = fator { ("+" | "-") fator } ;
fator = unaria { ("*" | "/") unaria } ;
unaria = ("-" | "nao") unaria | primaria ;
primaria = NUMERO | TEXTO | IDENTIFICADOR | "verdadeiro" | "falso" | "nulo" | "(" expressao ")" ;
```

A precedência, da menor para a maior, é: `ou`, `e`, igualdade, comparação, soma/subtração, multiplicação/divisão e operadores unários. Comentários começam com `#`; textos usam aspas duplas.
