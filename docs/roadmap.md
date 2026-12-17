# Roadmap técnico

Este documento separa o que já existe no repositório do que ainda precisa ser projetado, implementado e validado.

## Implementado
- [x] Lexer com posições e literais.
- [x] Parser por descida recursiva.
- [x] AST com expressões e comandos.
- [x] Verificações semânticas básicas.
- [x] Bytecode e máquina virtual de pilha.
- [x] Variáveis, expressões e atribuições.
- [x] Condicionais e laços.
- [x] Escopos de bloco.
- [x] Funções, parâmetros, retorno e recursão.
- [x] Otimização por dobra de constantes.
- [x] CLI, exemplos, testes e workflow de CI.

## Próximas entregas
- [ ] Sistema de tipos estático com inferência controlada.
- [ ] Tipos explícitos em declarações e assinaturas.
- [ ] Arrays e operações de coleção.
- [ ] Operadores de curto-circuito para expressões lógicas.
- [ ] Escopos léxicos completos e resolução de nomes por identificador interno.
- [ ] Recuperação sintática e diagnósticos com trechos do código.
- [ ] Depurador com breakpoints e inspeção de variáveis.
- [ ] Verificador de bytecode antes da execução.
- [ ] Serialização versionada de bytecode.
- [ ] Otimização de fluxo e eliminação de código morto.
- [ ] Backend para uma arquitetura de destino.

## Critérios para marcar uma entrega como concluída

Uma funcionalidade só deve ser marcada como concluída quando possuir especificação, implementação, testes automatizados, exemplo executável e documentação compatível com o comportamento real do compilador.
