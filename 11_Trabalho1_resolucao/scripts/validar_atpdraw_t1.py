"""Compara o caso A montado na interface do ATPDraw (atpdraw/T1_casoA.acp, rodado com F2) com o .atp
gerado pelo montar_caso_t1.py para o mesmo evento.

Uso:
  python validar_atpdraw_t1.py I   <pl4 do ATPDraw>   # item I: fechamento em 30 ms (pior caso do caso A)
  python validar_atpdraw_t1.py II  <pl4 do ATPDraw>   # item II: curto FT fase A no meio em 20 ms, abertura em 120 ms

Saida: ../validacao_atpdraw_<item>.csv (pico por no e fase, ATPDraw x script, em pu de 408 248 V).
"""
import csv
import sys
from pathlib import Path

import numpy as np

from pl4 import ler_pl4

VBASE = 408248.0
RAIZ = Path(__file__).resolve().parent.parent
SCRIPT = {
    "I": Path(r"C:/ATP/work/T1/A_I/T1_A_I_030p0ms/T1_A_I_030p0ms.pl4"),
    "II": Path(r"C:/ATP/work/T1/A_II/T1_A_II_FTA.pl4"),
}
# no no ATPDraw -> no no script (os nos internos da LT tem nomes automaticos X00nn no ATPDraw)
NOS = {
    "I": [("VFIM", "VFIM", "C1 terminal aberto (Ibiuna)"),
          ("B0122", "B0122", "barra Ibiuna"),
          ("B0895", "B0895", "barra Bateias")],
    "II": [("VFIM", "VFIM", "C1 terminal Ibiuna"),
           ("B0122", "B0122", "barra Ibiuna"),
           ("B0895", "B0895", "barra Bateias")],
}


def picos(pl4, no):
    t, s, _ = ler_pl4(pl4)
    return {f: float(np.max(np.abs(s[f"v:{no}{f}"]))) / VBASE for f in "ABC" if f"v:{no}{f}" in s}


def mapa_fases(atp_draw: Path, atp_script: Path) -> dict:
    """O ATPDraw pode renomear as fases da rede inteira (propagacao de sequencia de fases pelos objetos de
    transposicao). A renomeacao e global e consistente; ela e identificada pelo angulo das fontes (cartoes 14):
    a fase do script com angulo x corresponde a fase do ATPDraw com o mesmo angulo na mesma fonte."""
    def angulos(p):
        d = {}
        for ln in open(p, encoding="latin-1"):
            if ln.startswith("14G"):
                d[(ln[2:7], round(float(ln[30:40]), 3))] = ln[7]
        return d
    a, s = angulos(atp_draw), angulos(atp_script)
    m = {s[k]: a[k] for k in s if k in a}   # letra no script -> letra no ATPDraw
    assert sorted(m) == ["A", "B", "C"] and sorted(m.values()) == ["A", "B", "C"], m
    return m


def main():
    item, pl4_draw = sys.argv[1], Path(sys.argv[2])
    m = mapa_fases(pl4_draw.with_suffix(".atp"), SCRIPT[item].with_suffix(".atp"))
    print("fase no script -> fase no ATPDraw:", m)
    linhas = []
    for no_d, no_s, desc in NOS[item]:
        pd, ps = picos(pl4_draw, no_d), picos(SCRIPT[item], no_s)
        for f in "ABC":
            fd = m[f]
            if fd in pd and f in ps:
                linhas.append([no_d, desc, f, fd, round(pd[fd], 4), round(ps[f], 4), round(pd[fd] - ps[f], 4)])
    out = RAIZ / f"validacao_atpdraw_{item}.csv"
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["no", "descricao", "fase_relatorio", "fase_rotulo_atpdraw", "pico_atpdraw_pu", "pico_script_pu",
                    "diferenca_pu"])
        w.writerows(linhas)
    for l in linhas:
        print(*l, sep="\t")
    print("max |dif| =", max(abs(l[-1]) for l in linhas), "->", out)


if __name__ == "__main__":
    main()
