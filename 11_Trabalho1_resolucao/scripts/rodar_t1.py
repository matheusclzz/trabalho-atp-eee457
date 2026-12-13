"""Roda os itens I e II de um caso do Trabalho 1 e grava CSVs/figuras em 11_Trabalho1_resolucao/caso_<X>/.

I  : varredura do instante de fechamento (3 polos simultaneos) ao longo de 1 ciclo:
     t = 20 ms + k * 0,5 ms, k = 0..33. Pior caso por fase.
II : curto fase-terra franco na fase A do circuito 1 no meio da LT (C1J2) em t = 20 ms;
     disjuntores dos 2 terminais do circuito 1 abrem em t = 120 ms (1o zero de corrente). Tmax = 250 ms.

Uso: python rodar_t1.py A        (ou B)
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from atp_run import rodar, rodar_lote
from montar_caso_t1 import ROT_DIRETA, ROT_INVERSA, corredor_2xE3, montar, preparar_pch
from pl4 import ler_pl4
from lcc_jmarti import torre_E3
from torres import cdv4, corredor, csh7, csh7_nb

V = 408248.29
RES = Path(__file__).resolve().parent.parent
WORK = Path(r"C:\ATP\work\T1")
CORES = {"A": "tab:red", "B": "tab:green", "C": "tab:blue"}

CASOS = {
    "A": dict(rot1=ROT_DIRETA, rot2=ROT_DIRETA, conds=corredor_2xE3, tag="corr_2xE3",
              desc="2 circ. 500CST3 (4xGannet), eixos +-20 m, transposicao no mesmo sentido"),
    "B": dict(rot1=ROT_DIRETA, rot2=ROT_INVERSA, conds=corredor_2xE3, tag="corr_2xE3",
              desc="2 circ. 500CST3 (4xGannet), eixos +-20 m, ciclos de transposicao distintos"),
    # circuito duplo 500CDV4: posicoes (cima, meio, baixo); arranjo EPE esq. ABC / dir. CBA.
    # "mesmo sentido": em cada posicao a fase avanca A->B->C nos dois circuitos; "C_B": sentidos opostos.
    "C_A": dict(rot1=ROT_DIRETA, rot2=("CBA", "ACB", "BAC", "CBA"), conds=cdv4, tag="cdv4",
                desc="circuito duplo 500CDV4 (4xRail), transposicao no mesmo sentido"),
    "C_B": dict(rot1=ROT_DIRETA, rot2=("CBA", "BAC", "ACB", "CBA"), conds=cdv4, tag="cdv4",
                desc="circuito duplo 500CDV4 (4xRail), ciclos de transposicao distintos"),
    # Caso D: o JMarti do corredor 2xCSH7 da resultado espurio (circuito desligado com ~1,15 pu em regime;
    # ver RESULTADOS.md) -> modelo de parametros constantes (Bergeron, Ti real a 60 Hz).
    # A_berg: Caso A com o mesmo modelo Bergeron, para comparar D com A sem misturar efeito de modelo.
    "D": dict(rot1=ROT_DIRETA, rot2=ROT_DIRETA, conds=lambda: corredor(csh7), tag="berg_corr_2xCSH7",
              modelo="bergeron",
              desc="2 circ. LPNE 500CSH7 (6xRail), eixos +-20 m, transposicao no mesmo sentido; modelo Bergeron"),
    "A_berg": dict(rot1=ROT_DIRETA, rot2=ROT_DIRETA, conds=lambda: corredor(torre_E3), tag="berg_corr_2xE3",
                   modelo="bergeron",
                   desc="Caso A (2 circ. 500CST3, mesmo sentido) com modelo Bergeron, referencia para o Caso D"),
    # 13/12: sensibilidade do Caso C ao modelo de linha (o JMarti superestima a inducao no corredor CST3;
    # confirma se a ordem C_A < C_B da inducao vem da transposicao ou do modelo).
    "C_A_berg": dict(rot1=ROT_DIRETA, rot2=("CBA", "ACB", "BAC", "CBA"), conds=cdv4, tag="berg_cdv4",
                     modelo="bergeron",
                     desc="Caso C com transposicao de A (500CDV4) com modelo Bergeron (sensibilidade ao modelo)"),
    "C_B_berg": dict(rot1=ROT_DIRETA, rot2=("CBA", "BAC", "ACB", "CBA"), conds=cdv4, tag="berg_cdv4",
                     modelo="bergeron",
                     desc="Caso C com transposicao de B (500CDV4) com modelo Bergeron (sensibilidade ao modelo)"),
    "B_berg": dict(rot1=ROT_DIRETA, rot2=ROT_INVERSA, conds=lambda: corredor(torre_E3), tag="berg_corr_2xE3",
                   modelo="bergeron",
                   desc="Caso B (2 circ. 500CST3, ciclos distintos) com modelo Bergeron (sensibilidade ao modelo)"),
}
NOS_I = {"VFIM": "C1 terminal aberto (Ibiuna)", "X0044": "C1 terminal fonte (Bateias)",
         "C1J2": "C1 meio", "C2J2": "C2 meio (em operacao)", "B0122": "barra Ibiuna"}
T_FECHA = [0.020 + 0.0005 * k for k in range(34)]


def pico(v, t, t0=None, t1=None):
    m = np.ones_like(t, bool)
    if t0 is not None:
        m &= t >= t0
    if t1 is not None:
        m &= t < t1
    i = np.argmax(np.abs(v[m]))
    return abs(v[m][i]) / V, t[m][i]


def item_I(caso: str, cfg: dict, pch) -> None:
    saida = RES / f"caso_{caso}"
    saida.mkdir(exist_ok=True)
    atps = []
    for tf in T_FECHA:
        nome = f"T1_{caso}_I_{tf * 1e3:05.1f}ms".replace(".", "p")
        atps.append(montar(nome, WORK / f"{caso}_I" / nome, pch, rot1=cfg["rot1"], rot2=cfg["rot2"],
                           modo="I", t_fecha=tf, tmax=0.1, iplot=1, descricao=f"caso {caso}"))
    pl4s = rodar_lote(atps, paralelos=4)

    linhas = []
    for tf, p in zip(T_FECHA, pl4s):
        t, s, _ = ler_pl4(p)
        lin = {"t_fecha_ms": round(tf * 1e3, 2)}
        for no in NOS_I:
            for f in "ABC":
                lin[f"{no}{f}"] = round(pico(s[f"v:{no}{f}"], t, tf)[0], 4)
        # tensao induzida no C1 (desligado) antes do fechamento, regime (ultimo ciclo antes de tf)
        for f in "ABC":
            lin[f"induzida_VFIM{f}"] = round(pico(s[f"v:VFIM{f}"], t, tf - 1 / 60, tf)[0], 4)
        linhas.append(lin)
    with open(saida / f"{caso}_I_varredura.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)

    # pior caso e figura de varredura
    resumo = []
    for no, desc in NOS_I.items():
        for f in "ABC":
            k = int(np.argmax([l[f"{no}{f}"] for l in linhas]))
            resumo.append({"no": no, "descricao": desc, "fase": f, "pico_max_pu": linhas[k][f"{no}{f}"],
                           "t_fecha_ms": linhas[k]["t_fecha_ms"],
                           "pico_min_pu": min(l[f"{no}{f}"] for l in linhas),
                           "pico_medio_pu": round(float(np.mean([l[f"{no}{f}"] for l in linhas])), 4)})
    with open(saida / f"{caso}_I_resumo.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(resumo[0]))
        w.writeheader()
        w.writerows(resumo)

    fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
    for a, no in zip(ax, ("VFIM", "X0044")):
        for f in "ABC":
            a.plot([l["t_fecha_ms"] for l in linhas], [l[f"{no}{f}"] for l in linhas], "o-", ms=3,
                   color=CORES[f], label=f"fase {f}")
        a.set_title(f"Caso {caso}-I: {NOS_I[no]}")
        a.set_xlabel("instante de fechamento (ms)")
        a.grid(alpha=0.3)
        a.legend(fontsize=8)
    ax[0].set_ylabel("pico de tensão (pu)")
    fig.tight_layout()
    fig.savefig(saida / f"{caso}_I_varredura.png", dpi=130)
    plt.close(fig)

    # formas de onda do pior caso do terminal aberto
    kpior = int(np.argmax([max(l[f"VFIM{f}"] for f in "ABC") for l in linhas]))
    t, s, _ = ler_pl4(pl4s[kpior])
    fig, ax = plt.subplots(3, 1, figsize=(9, 8), sharex=True)
    for a, no in zip(ax, ("VFIM", "X0044", "C2J2")):
        for f in "ABC":
            a.plot(t * 1e3, s[f"v:{no}{f}"] / V, color=CORES[f], lw=0.8, label=f"fase {f}")
        a.set_title(f"{NOS_I[no]} ({no})")
        a.set_ylabel("pu")
        a.grid(alpha=0.3)
        a.legend(loc="upper right", fontsize=8)
    ax[-1].set_xlabel("tempo (ms)")
    fig.suptitle(f"Caso {caso}-I: pior caso, fechamento em {linhas[kpior]['t_fecha_ms']} ms")
    fig.tight_layout()
    fig.savefig(saida / f"{caso}_I_pior_caso.png", dpi=130)
    plt.close(fig)
    atp_pior = atps[kpior]
    for ext in (".atp", ".lis"):
        (saida / (atp_pior.stem + ext)).write_bytes(atp_pior.with_suffix(ext).read_bytes())
    print(f"[{caso}-I] pior caso terminal aberto: t = {linhas[kpior]['t_fecha_ms']} ms, "
          + ", ".join(f"{f} {linhas[kpior][f'VFIM{f}']:.3f}" for f in "ABC"))


NOS_II = ("VFIM", "X0044", "B0122", "B0895", "C1J2", "C2J1", "C2J2", "C2J3")
JANELAS_II = {"pre_falta": (0, 0.020), "falta": (0.020, 0.120), "abertura": (0.120, 0.160),
              "pos_abertura": (0.160, 0.250)}


def amplitude_60hz(v, t, t0=0.200, t1=0.250):
    """Amplitude (pu) da componente de 60 Hz por minimos quadrados: constante + rampa + cos + sen.
    A rampa absorve a deriva da carga residual do JMarti; o resto (oscilacoes da linha aberta) vira residuo."""
    m = (t >= t0) & (t <= t1)
    tt = t[m] - t0
    w = 2 * np.pi * 60
    M = np.column_stack([np.ones_like(tt), tt, np.cos(w * tt), np.sin(w * tt)])
    k, *_ = np.linalg.lstsq(M, v[m] / V, rcond=None)
    return float(np.hypot(k[2], k[3]))


def tabela_II(t, s) -> list[dict]:
    """Picos por janela + carga residual CC logo apos a abertura (media 140-160 ms) + amplitude de 60 Hz
    em 200-250 ms. Substitui as colunas antigas final_cc/final_ca (medidas no fim, contaminadas pela deriva
    do JMarti e pelas oscilacoes da linha aberta; ver RESPOSTA_CLAUDE_CODE.md)."""
    linhas = []
    for no in NOS_II:
        for f in "ABC":
            v = s[f"v:{no}{f}"]
            lin = {"no": no, "fase": f}
            for j, (a, b) in JANELAS_II.items():
                lin[f"pico_{j}_pu"] = round(pico(v, t, a, b)[0], 4)
            m = (t >= 0.140) & (t < 0.160)
            lin["cc_140_160ms_pu"] = round(float(np.mean(v[m])) / V, 4)
            lin["ind60hz_200_250ms_pu"] = round(amplitude_60hz(v, t), 4)
            linhas.append(lin)
    return linhas


def gravar_tabela_II(t, s, destino: Path) -> None:
    linhas = tabela_II(t, s)
    with open(destino, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)


def item_II(caso: str, cfg: dict, pch) -> None:
    saida = RES / f"caso_{caso}"
    nome = f"T1_{caso}_II_FTA"
    atp = montar(nome, WORK / f"{caso}_II", pch, rot1=cfg["rot1"], rot2=cfg["rot2"], modo="II",
                 t_curto=0.020, t_abre=0.120, fase_curto="A", tmax=0.25, iplot=1,
                 saidas=("VFIM", "X0044", "B0122", "B0895", "C1J2", "C2J1", "C2J2", "C2J3"),
                 descricao=f"caso {caso}")
    p = rodar(atp)
    t, s, _ = ler_pl4(p)
    gravar_tabela_II(t, s, saida / f"{caso}_II_picos.csv")
    lis = atp.with_suffix(".lis").read_text("latin1", errors="replace")
    eventos = [l.split("***")[1].strip() for l in lis.splitlines() if "***" in l and "switch" in l]
    (saida / f"{caso}_II_eventos_chaves.txt").write_text("\n".join(eventos), encoding="utf-8")

    fig, ax = plt.subplots(5, 1, figsize=(10, 12), sharex=True)
    for a, (no, tit) in zip(ax, [("VFIM", "C1 terminal Ibiúna (lado linha)"), ("X0044", "C1 terminal Bateias (lado linha)"),
                                 ("B0122", "barra Ibiúna"), ("C2J2", "C2 (sem defeito) meio da linha")]):
        for f in "ABC":
            a.plot(t * 1e3, s[f"v:{no}{f}"] / V, color=CORES[f], lw=0.7, label=f"fase {f}")
        a.set_title(tit)
        a.set_ylabel("pu")
        a.grid(alpha=0.3)
        a.legend(loc="upper right", fontsize=7)
    ax[4].plot(t * 1e3, s["c:C1J2A"] / 1e3, color="k", lw=0.8)
    ax[4].set_title("corrente de falta, fase A no meio do C1 (kA)")
    ax[4].grid(alpha=0.3)
    ax[-1].set_xlabel("tempo (ms)")
    for a in ax:
        a.axvline(20, color="0.5", ls=":")
        a.axvline(120, color="0.5", ls=":")
    fig.suptitle(f"Caso {caso}-II: curto FT na fase A no meio do C1 em 20 ms; abertura em 120 ms")
    fig.tight_layout()
    fig.savefig(saida / f"{caso}_II_formas_de_onda.png", dpi=120)
    plt.close(fig)
    for ext in (".atp", ".lis"):
        (saida / (atp.stem + ext)).write_bytes(atp.with_suffix(ext).read_bytes())
    print(f"[{caso}-II] eventos: " + "; ".join(eventos))


def main(caso: str) -> None:
    cfg = CASOS[caso]
    pch = preparar_pch(cfg["conds"](), cfg["tag"], cfg.get("modelo", "jmarti"))
    (RES / f"caso_{caso}").mkdir(exist_ok=True)
    (RES / f"caso_{caso}" / "DESCRICAO.txt").write_text(cfg["desc"] + "\n", encoding="utf-8")
    item_I(caso, cfg, pch)
    item_II(caso, cfg, pch)


if __name__ == "__main__":
    for c in sys.argv[1:]:
        main(c)
