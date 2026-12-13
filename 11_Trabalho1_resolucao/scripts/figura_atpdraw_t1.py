"""Figura ATPDraw x script para o caso A (tensao no terminal de Ibiuna, VFIM, circuito 1).
Item I: fechamento em Bateias em 30 ms. Item II: curto FT no meio em 20 ms e abertura a partir de 120 ms.
As fases do ATPDraw sao renomeadas para as letras do relatorio (ver validar_atpdraw_t1.mapa_fases).
Saida: ../figuras_atpdraw/fig_atpdraw_x_script.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pl4 import ler_pl4
from validar_atpdraw_t1 import SCRIPT, VBASE, mapa_fases

RAIZ = Path(__file__).resolve().parent.parent
DRAW = {"I": Path(r"C:/ATP/work/T1/atpdraw/T1_casoA_I.pl4"), "II": Path(r"C:/ATP/work/T1/atpdraw/T1_casoA_II.pl4")}
TIT = {"I": "Item I: energização por Bateias, fechamento em 30 ms",
       "II": "Item II: curto FT (fase A) no meio em 20 ms, abertura a partir de 120 ms"}
COR = {"A": "#1f77b4", "B": "#d62728", "C": "#2ca02c"}

fig, axs = plt.subplots(2, 1, figsize=(10, 7.5))
for ax, item in zip(axs, ("I", "II")):
    m = mapa_fases(DRAW[item].with_suffix(".atp"), SCRIPT[item].with_suffix(".atp"))
    td, sd, _ = ler_pl4(DRAW[item])
    ts, ss, _ = ler_pl4(SCRIPT[item])
    for f in "ABC":
        ax.plot(ts * 1e3, ss[f"v:VFIM{f}"] / VBASE, color=COR[f], lw=2.2, alpha=0.35,
                label=f"fase {f}, script" if item == "I" else None)
        ax.plot(td * 1e3, sd[f"v:VFIM{m[f]}"] / VBASE, color=COR[f], lw=0.8, ls="--",
                label=f"fase {f}, ATPDraw" if item == "I" else None)
    ax.set_title(TIT[item], fontsize=10)
    ax.set_ylabel("VFIM (pu)")
    ax.grid(alpha=0.3)
axs[1].set_xlabel("t (ms)")
axs[0].legend(ncol=3, fontsize=8, loc="lower left")
fig.suptitle("Caso A, terminal de Ibiúna do circuito 1: ATPDraw (tracejado) x montador por script (faixa clara)",
             fontsize=11)
fig.tight_layout()
out = RAIZ / "figuras_atpdraw" / "fig_atpdraw_x_script.png"
fig.savefig(out, dpi=150)
print(out)
