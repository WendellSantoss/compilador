# Gramática da linguagem Lusitano

A gramática abaixo usa notação EBNF. Terminais entre aspas representam palavras ou símbolos da linguagem.

    programa       = { declaracao } ;
    declaracao     = variavel | escrita | condicional | repeticao | bloco | atribuicao | expressao_stmt ;
    variavel       = "variavel" IDENTIFICADOR [ "=" expressao ] ";" ;
    escrita        = "escreva" "(" expressao ")" ";" ;
    condicional    = "se" "(" expressao ")" declaracao [ "senao" declaracao ] ;
    repeticao      = "enquanto" "(" expressao ")" declaracao ;
    bloco          = "{" { declaracao } "}" ;
    atribuicao     = IDENTIFICADOR "=" expressao ";" ;
    expressao      = logica_ou ;
    logica_ou      = logica_e { "ou" logica_e } ;
    logica_e       = igualdade { "e" igualdade } ;
    igualdade      = comparacao { ("==" | "!=") comparacao } ;
    comparacao     = termo { ("<" | "<=" | ">" | ">=") termo } ;
    termo          = fator { ("+" | "-") fator } ;
    fator          = unaria { ("*" | "/") unaria } ;
    unaria         = ("-" | "nao") unaria | primaria ;
    primaria       = NUMERO | TEXTO | IDENTIFICADOR | "verdadeiro" | "falso" | "nulo" | "(" expressao ")" ;

## Precedência

Da menor para a maior: ou, e, igualdade, comparação, adição/subtração, multiplicação/divisão e operadores unários.

## Escopos

Cada bloco entre chaves abre um escopo léxico. A implementação atual proíbe sombrear uma variável já visível, pois o ambiente da máquina virtual ainda usa nomes simples para endereçar variáveis. Essa restrição evita divergência entre validação semântica e execução.
