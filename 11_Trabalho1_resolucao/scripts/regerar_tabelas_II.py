"""Regenera caso_<X>/<X>_II_picos.csv a partir dos .pl4 ja simulados (C:\\ATP\\work\\T1\\<X>_II), sem rodar o ATP.
Uso: python regerar_tabelas_II.py A B C_A C_B A_berg D
"""
import sys

from pl4 import ler_pl4
from rodar_t1 import RES, WORK, gravar_tabela_II

for caso in sys.argv[1:]:
    t, s, _ = ler_pl4(WORK / f"{caso}_II" / f"T1_{caso}_II_FTA.pl4")
    gravar_tabela_II(t, s, RES / f"caso_{caso}" / f"{caso}_II_picos.csv")
    print("ok", caso)
