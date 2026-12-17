import argparse
import sys
from pathlib import Path

from .compilador import Compilador
from .tokens import ErroCompilacao
from .vm import MaquinaVirtual


def criar_parser_argumentos():
    parser = argparse.ArgumentParser(
        prog="lusitano",
        description="Compila e executa programas escritos em Lusitano.",
    )
    parser.add_argument("arquivo", type=Path, help="Arquivo-fonte com extensão .lus.")
    parser.add_argument("--tokens", action="store_true", help="Exibe os tokens gerados.")
    parser.add_argument("--bytecode", action="store_true", help="Exibe o bytecode gerado.")
    parser.add_argument(
        "--somente-compilar",
        action="store_true",
        help="Compila o programa sem executar a máquina virtual.",
    )
    parser.add_argument("--otimizar", action="store_true", help="Ativa a otimização da AST.")
    parser.add_argument("--rastrear", action="store_true", help="Exibe o rastreamento da VM.")
    parser.add_argument(
        "--limite",
        type=int,
        default=1_000_000,
        help="Número máximo de instruções executadas (padrão: 1000000).",
    )
    return parser


def main():
    parser = criar_parser_argumentos()
    argumentos = parser.parse_args()

    try:
        fonte = argumentos.arquivo.read_text(encoding="utf-8")
        tokens, _, codigo = Compilador().compilar(
            fonte,
            otimizar=argumentos.otimizar,
        )

        if argumentos.tokens:
            for token in tokens:
                print(
                    f"{token.linha}:{token.coluna} "
                    f"{token.tipo.name:<18} {token.lexema!r}"
                )

        if argumentos.bytecode:
            for indice, instrucao in enumerate(codigo):
                print(f"{indice:04d} {instrucao}")

        if not argumentos.somente_compilar:
            maquina = MaquinaVirtual(
                limite_instrucoes=argumentos.limite,
                rastrear=argumentos.rastrear,
            )
            maquina.executar(codigo)

    except (OSError, ErroCompilacao) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
