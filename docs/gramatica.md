# Gramática da linguagem Lusitano

A gramática utiliza notação EBNF. Terminais entre aspas representam palavras reservadas ou símbolos.

```ebnf
programa       = { declaracao } ;
declaracao     = funcao | variavel | escrita | retorno | condicional
               | repeticao | bloco | atribuicao | expressao_stmt ;
funcao         = "funcao" IDENTIFICADOR "(" [ parametros ] ")" bloco ;
parametros     = IDENTIFICADOR { "," IDENTIFICADOR } ;
variavel       = "variavel" IDENTIFICADOR [ "=" expressao ] ";" ;
escrita        = "escreva" "(" expressao ")" ";" ;
retorno        = "retorne" [ expressao ] ";" ;
condicional    = "se" "(" expressao ")" declaracao [ "senao" declaracao ] ;
repeticao      = "enquanto" "(" expressao ")" declaracao ;
bloco          = "{" { declaracao } "}" ;
atribuicao     = IDENTIFICADOR "=" expressao ";" ;
expressao_stmt = expressao ";" ;
expressao      = logica_ou ;
logica_ou      = logica_e { "ou" logica_e } ;
logica_e       = igualdade { "e" igualdade } ;
igualdade      = comparacao { ("==" | "!=") comparacao } ;
comparacao     = termo { ("<" | "<=" | ">" | ">=") termo } ;
termo          = fator { ("+" | "-") fator } ;
fator          = unaria { ("*" | "/") unaria } ;
unaria         = ("-" | "nao") unaria | primaria ;
primaria       = NUMERO | TEXTO | IDENTIFICADOR [ "(" [ argumentos ] ")" ]
               | "verdadeiro" | "falso" | "nulo" | "(" expressao ")" ;
argumentos     = expressao { "," expressao } ;
```

## Precedência

Da menor para a maior: ou, e, igualdade, comparação, adição/subtração, multiplicação/divisão e operadores unários.

## Restrições semânticas

- Uma variável precisa estar declarada antes de ser utilizada.
- Não é permitido declarar novamente um nome visível no mesmo encadeamento de escopos.
- Uma função deve possuir nome único.
- A quantidade de argumentos deve corresponder à quantidade de parâmetros.
- `retorne` só pode ocorrer dentro de uma função.
- Funções são declaradas no escopo superior.
- Cada bloco entre chaves cria um escopo léxico.

A implementação da máquina virtual mantém ambientes locais para chamadas de função e não implementa closures ou captura de variáveis externas.
