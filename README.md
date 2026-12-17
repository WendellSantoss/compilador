# Compilador Lusitano

Compilador educacional de uma linguagem de programação própria, implementado em Python. O projeto demonstra um pipeline de compilação com análise léxica, análise sintática, AST, validação semântica, geração de bytecode e execução em máquina virtual de pilha.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python)
![Licença](https://img.shields.io/badge/licença-MIT-0B806B?style=for-the-badge)

## Arquitetura

Código-fonte → Lexer → Parser → AST → Análise semântica → Bytecode → Máquina virtual.

| Módulo | Responsabilidade |
|---|---|
| `lexer.py` | Converter caracteres em tokens com linha e coluna. |
| `parser.py` | Validar a gramática por descida recursiva. |
| `ast.py` | Modelar expressões e comandos. |
| `semantica.py` | Detectar declarações duplicadas e variáveis não declaradas. |
| `bytecode.py` | Gerar instruções para VM de pilha. |
| `vm.py` | Executar instruções e gerenciar variáveis. |

## Linguagem

```text
variavel nome = "Mundo";
variavel base = 6;
variavel dobro = base * 2;
escreva("Olá, " + nome);
escreva(dobro);
```

Palavras-chave: `variavel`, `escreva`, `verdadeiro`, `falso`, `nulo`, `e`, `ou`, `nao`.

Operadores: `+`, `-`, `*`, `/`, `==`, `!=`, `<`, `<=`, `>`, `>=`.

Comentários de linha começam com `#`. Textos usam aspas duplas.

## Instalação

Requer Python 3.11 ou superior.

```bash
git clone https://github.com/WendellSantoss/compilador.git
cd compilador
python -m venv .venv
```

Windows PowerShell: `.venv\\Scripts\\Activate.ps1`  
Linux/macOS: `source .venv/bin/activate`

```bash
python -m pip install -e .
```

## Execução

```bash
python -m lusitano exemplos/ola.lus
python -m lusitano exemplos/ola.lus --tokens
python -m lusitano exemplos/ola.lus --bytecode
python -m lusitano exemplos/ola.lus --somente-compilar
```

## Testes

```bash
python -m unittest discover -s testes -v
```

A integração contínua executa os testes em Python 3.11, 3.12 e 3.13.

## Estrutura

```text
compilador/
├── .github/workflows/testes.yml
├── docs/
├── exemplos/
├── lusitano/
├── testes/
├── LICENSE
├── .gitignore
├── pyproject.toml
└── README.md
```

## Gramática resumida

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
primaria = NUMERO | TEXTO | IDENTIFICADOR | booleano | nulo | "(" expressao ")" ;
```

## Estado e roadmap

O núcleo inicial implementa declarações, atribuições, expressões aritméticas e lógicas, comparações, impressão, validação semântica básica, bytecode e VM. Ainda não há suporte a funções, blocos, condicionais, laços, sistema de tipos estático completo, otimizações ou depurador.

- [x] Estrutura modular do compilador.
- [x] Lexer com posição dos tokens e comentários.
- [x] Parser e AST.
- [x] Verificação semântica inicial.
- [x] Bytecode e máquina virtual.
- [x] CLI, exemplos, testes e CI.
- [ ] Condicionais e laços.
- [ ] Funções e escopos léxicos.
- [ ] Sistema de tipos estático.
- [ ] Otimizador de código intermediário.
- [ ] Depurador passo a passo.
- [ ] Documentação completa da especificação.

## Princípios

Separação de responsabilidades, erros explícitos, determinismo, testabilidade e evolução incremental. Cada recurso novo deve incluir testes e documentação.

## Licença

Distribuído sob a licença MIT. Consulte `LICENSE`.

---

Lusitano — construindo uma linguagem, instrução por instrução.
