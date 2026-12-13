"""Recalculo independente (revisao de 13/12/2026) dos numeros do comparativo.csv a partir dos .pl4.

Nao reaproveita as funcoes de rodar_t1.py: le cada .pl4 e recalcula
  item I : pico maximo e medio (34 fechamentos de 20,0 a 36,5 ms) em VFIM, X0044 e C2J2;
           tensao no C1 desligado antes do fechamento (max |VFIM| para t < t_fecha);
  item II: picos por janela (falta 20-120 ms, abertura 120-160 ms), carga residual (media 140-160 ms)
           e amplitude de 60 Hz em 200-250 ms (MQ: constante + rampa + cos + sen).
Compara com ../comparativo.csv e grava ../recalculo_numeros.csv. Diferenca esperada: arredondamento (< 0,001).
"""
import csv
from pathlib import Path

import numpy as np

from pl4 import ler_pl4

V = 408248.29
RES = Path(__file__).resolve().parent.parent
W = Path(r"C:\ATP\work\T1")
CASOS = ["A", "B", "C_A", "C_B", "A_berg", "D"]
TF = [0.020 + 0.0005 * k for k in range(34)]


def amp60(t, v, t0=0.2, t1=0.25):
    m = (t >= t0) & (t <= t1)
    tt = t[m] - t0
    w = 2 * np.pi * 60
    c = np.linalg.lstsq(np.column_stack([np.ones_like(tt), tt, np.cos(w * tt), np.sin(w * tt)]), v[m], rcond=None)[0]
    return float(np.hypot(c[2], c[3]))


def pk(t, v, a=None, b=None):
    m = np.ones_like(t, bool)
    if a is not None:
        m &= t >= a
    if b is not None:
        m &= t < b
    return float(np.max(np.abs(v[m])))


_linhas = list(csv.DictReader(open(RES / "comparativo.csv", encoding="utf-8")))
ref = {c: {r["grandeza (pu)"]: r[c] for r in _linhas} for c in CASOS}
saida, piores = [], 0.0
for c in CASOS:
    pic = {n: np.zeros((34, 3)) for n in ("VFIM", "X0044", "C2J2")}
    ind = np.zeros((34, 3))
    for k, tf in enumerate(TF):
        nome = f"T1_{c}_I_{tf * 1e3:05.1f}ms".replace(".", "p")
        t, s, _ = ler_pl4(W / f"{c}_I" / nome / f"{nome}.pl4")
        for n in pic:
            pic[n][k] = [pk(t, s[f"v:{n}{f}"]) / V for f in "ABC"]
        ind[k] = [pk(t, s[f"v:VFIM{f}"], None, tf) / V for f in "ABC"]
    t, s, _ = ler_pl4(W / f"{c}_II" / f"T1_{c}_II_FTA.pl4")
    novo = {
        "I: pico max terminal aberto (A/B/C)": pic["VFIM"].max(0),
        "I: pico medio terminal aberto (A/B/C)": pic["VFIM"].mean(0),
        "I: pico max terminal fonte (A/B/C)": pic["X0044"].max(0),
        "I: pico max meio do C2 em operacao (A/B/C)": pic["C2J2"].max(0),
        "I: induzida no C1 desligado, antes do fechamento (A/B/C)": ind.max(0),
        "II: terminais C1 Ibiuna durante a falta (A/B/C)": [pk(t, s[f"v:VFIM{f}"], .02, .12) / V for f in "ABC"],
        "II: terminais C1 Ibiuna na abertura 120-160 ms (A/B/C)": [pk(t, s[f"v:VFIM{f}"], .12, .16) / V for f in "ABC"],
        "II: terminais C1 Bateias na abertura 120-160 ms (A/B/C)": [pk(t, s[f"v:X0044{f}"], .12, .16) / V for f in "ABC"],
        "II: C2 meio durante a falta (A/B/C)": [pk(t, s[f"v:C2J2{f}"], .02, .12) / V for f in "ABC"],
        "II: C2 meio na abertura (A/B/C)": [pk(t, s[f"v:C2J2{f}"], .12, .16) / V for f in "ABC"],
        "II: C1 desligado, carga residual CC 140-160 ms (A/B/C)":
            [float(np.mean(s[f"v:VFIM{f}"][(t >= .14) & (t < .16)])) / V for f in "ABC"],
        "II: C1 desligado, inducao 60 Hz pelo C2, 200-250 ms (A/B/C)":
            [amp60(t, s[f"v:VFIM{f}"]) / V for f in "ABC"],
    }
    for chave, val in novo.items():
        r = [float(x) for x in ref[c][chave].split("/")]
        d = max(abs(a - b) for a, b in zip(val, r))
        piores = max(piores, d)
        saida.append([c, chave, " / ".join(f"{x:.3f}" for x in val), ref[c][chave], f"{d:.4f}"])
        print(f"{c:7s} {d:.4f}  {chave}")

with open(RES / "recalculo_numeros.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["caso", "grandeza", "recalculado", "comparativo.csv", "dif_max"])
    w.writerows(saida)
print("maior diferenca:", round(piores, 4))
