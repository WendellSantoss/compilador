"""Interface de linha de comando."""
import argparse
import sys
from pathlib import Path
from .compilador import Compilador
from .vm import MaquinaVirtual
from .tokens import ErroCompilacao

def main():
    p=argparse.ArgumentParser(prog="lusitano",description="Compila e executa programas Lusitano.")
    p.add_argument("arquivo",type=Path); p.add_argument("--tokens",action="store_true")
    p.add_argument("--bytecode",action="store_true"); p.add_argument("--somente-compilar",action="store_true")
    a=p.parse_args()
    try:
        fonte=a.arquivo.read_text(encoding="utf-8"); tokens,_,codigo=Compilador().compilar(fonte)
        if a.tokens:
            for t in tokens: print(f"{t.linha}:{t.coluna} {t.tipo.name:<18} {t.lexema!r}")
        if a.bytecode:
            for i,ins in enumerate(codigo): print(f"{i:04d}  {ins}")
        if not a.somente_compilar: MaquinaVirtual().executar(codigo)
    except (OSError,ErroCompilacao) as erro:
        print(f"Erro: {erro}",file=sys.stderr); return 1
    return 0

if __name__=="__main__": raise SystemExit(main())
