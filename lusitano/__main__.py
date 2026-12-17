import argparse,sys
from pathlib import Path
from .compilador import Compilador
from .vm import MaquinaVirtual
from .tokens import ErroCompilacao
def main():
 p=argparse.ArgumentParser(prog="lusitano",description="Compila e executa programas Lusitano.")
 p.add_argument("arquivo",type=Path); p.add_argument("--tokens",action="store_true"); p.add_argument("--bytecode",action="store_true"); p.add_argument("--somente-compilar",action="store_true"); p.add_argument("--otimizar",action="store_true"); p.add_argument("--rastrear",action="store_true"); p.add_argument("--limite",type=int,default=1000000)
 a=p.parse_args()
 try:
  fonte=a.arquivo.read_text(encoding="utf-8"); ts,_,codigo=Compilador().compilar(fonte,otimizar=a.otimizar)
  if a.tokens:
   for t in ts: print(f"{t.linha}:{t.coluna} {t.tipo.name:<18} {t.lexema!r}")
  if a.bytecode:
   for i,x in enumerate(codigo): print(f"{i:04d} {x}")
  if not a.somente_compilar: MaquinaVirtual(limite_instrucoes=a.limite,rastrear=a.rastrear).executar(codigo)
 except (OSError,ErroCompilacao) as e: print(f"Erro: {e}",file=sys.stderr); return 1
 return 0
if __name__=="__main__": raise SystemExit(main())
