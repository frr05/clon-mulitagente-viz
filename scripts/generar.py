"""Regenera los dos archivos de datos del tablero (rama datos-actuales).

    python scripts/generar.py            # 05_tablero y 06_antes_despues

En esta rama el tablero se arma con los árboles actuales, así que:
- no hay matriz de RITP (07_matriz.py ya no se corre y visor/matriz/ se quitó);
- no se valida contra el original: con datos nuevos los valores no calzan por diseño.

La salida de cada paso se ve en pantalla y queda también en MT v4/armar_clon.log.
"""
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
LOG = AQUI.parents[1] / "armar_clon.log"
PASOS = ["05_tablero.py", "06_antes_despues.py"]


def correr(script: str, log) -> int:
    print(f"\n=== {script}", flush=True)
    log.write(f"\n=== {time.strftime('%Y-%m-%d %H:%M:%S')} {script}\n")
    p = subprocess.Popen([sys.executable, "-u", str(AQUI / script)], cwd=AQUI.parent,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    for linea in p.stdout:
        print(linea, end="", flush=True)
        log.write(linea)
        log.flush()
    return p.wait()


def main():
    t0 = time.time()
    with LOG.open("w", encoding="utf-8") as log:
        for i, s in enumerate(PASOS):
            print(f"\n[{100 * i // len(PASOS)} %] paso {i + 1} de {len(PASOS)}  ({time.time() - t0:.0f} s)", flush=True)
            cod = correr(s, log)
            if cod != 0:
                print(f"\n{s} terminó con error ({cod}). Log: {LOG}")
                sys.exit(cod)
    print(f"\n[100 %] listo en {time.time() - t0:.0f} s. Log: {LOG}")


if __name__ == "__main__":
    main()
