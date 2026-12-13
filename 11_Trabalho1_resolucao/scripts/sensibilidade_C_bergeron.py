"""Sensibilidade do Caso C ao modelo de linha (13/12/2026).

Compara JMarti x Bergeron nos casos C_A e C_B (e A x A_berg como referencia), com as mesmas grandezas e
janelas do comparativo.csv. Grava ../sensibilidade_C_bergeron.csv e imprime a tabela.
Uso: python sensibilidade_C_bergeron.py
"""
import csv
from pathlib import Path

import numpy as np

from pl4 import ler_pl4
V = 408248.29
W = Path(r"C:\ATP\work\T1")
TF = [0.020 + 0.0005 * k for k in range(34)]
RES = Path(__file__).resolve().parent.parent


def amp60(t, v, t0=0.2, t1=0.25):  # mesmo ajuste do recalcular_numeros_t1.py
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


PARES = [("A", "A_berg"), ("B", "B_berg"), ("C_A", "C_A_berg"), ("C_B", "C_B_berg")]


def grandezas(c: str) -> dict:
    pic = {n: np.zeros((34, 3)) for n in ("VFIM", "X0044", "C2J2")}
    ind = np.zeros((34, 3))
    for k, tf in enumerate(TF):
        nome = f"T1_{c}_I_{tf * 1e3:05.1f}ms".replace(".", "p")
        t, s, _ = ler_pl4(W / f"{c}_I" / nome / f"{nome}.pl4")
        for n in pic:
            pic[n][k] = [pk(t, s[f"v:{n}{f}"]) / V for f in "ABC"]
        ind[k] = [pk(t, s[f"v:VFIM{f}"], None, tf) / V for f in "ABC"]
    t, s, _ = ler_pl4(W / f"{c}_II" / f"T1_{c}_II_FTA.pl4")
    return {
        "I: pico max terminal aberto": pic["VFIM"].max(0),
        "I: pico max terminal fonte": pic["X0044"].max(0),
        "I: pico max meio do C2": pic["C2J2"].max(0),
        "I: induzida no C1 desligado antes do fechamento": ind.max(0),
        "II: Ibiuna na abertura 120-160 ms": [pk(t, s[f"v:VFIM{f}"], .12, .16) / V for f in "ABC"],
        "II: Bateias na abertura 120-160 ms": [pk(t, s[f"v:X0044{f}"], .12, .16) / V for f in "ABC"],
        "II: C2 meio durante a falta": [pk(t, s[f"v:C2J2{f}"], .02, .12) / V for f in "ABC"],
        "II: C2 meio na abertura": [pk(t, s[f"v:C2J2{f}"], .12, .16) / V for f in "ABC"],
        "II: carga residual 140-160 ms": [float(np.mean(s[f"v:VFIM{f}"][(t >= .14) & (t < .16)])) / V
                                          for f in "ABC"],
        "II: 60 Hz induzida no C1 200-250 ms": [amp60(t, s[f"v:VFIM{f}"]) / V for f in "ABC"],
    }


def fmt(v):
    return " / ".join(f"{x:.3f}" for x in v)


if __name__ == "__main__":
    casos = [c for par in PARES for c in par]
    dados = {c: grandezas(c) for c in casos}
    linhas = []
    for g in dados["A"]:
        linhas.append({"grandeza (pu, A/B/C)": g, **{c: fmt(dados[c][g]) for c in casos}})
    with open(RES / "sensibilidade_C_bergeron.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    for l in linhas:
        print(l["grandeza (pu, A/B/C)"])
        for c in casos:
            print(f"   {c:9s} {l[c]}")
