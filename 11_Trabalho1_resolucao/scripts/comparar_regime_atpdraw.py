"""Compara a solucao fasorial de regime (todas as barras B####) do caso montado no ATPDraw com a do .atp
gerado por script, desfazendo a renomeacao global de fases do ATPDraw (mapa_fases).
Uso: python comparar_regime_atpdraw.py
"""
import re
from pathlib import Path

from validar_atpdraw_t1 import SCRIPT, mapa_fases

DRAW = {"I": Path(r"C:/ATP/work/T1/atpdraw/T1_casoA_I.lis"), "II": Path(r"C:/ATP/work/T1/atpdraw/T1_casoA_II.lis")}


def fasores(lis: Path) -> dict:
    """{no: (modulo, angulo)} das linhas 'Bus K' da solucao de regime (primeira ocorrencia de cada no)."""
    L = lis.read_text(encoding="latin-1").splitlines()
    i = next(k for k, l in enumerate(L) if l.startswith("Sinusoidal steady-state phasor solution, branch by branch"))
    out = {}
    for k in range(i, len(L) - 1):
        m = re.match(r"^ (\S{2,6})\s+(\S+)\s+(\S+)\s", L[k])
        if m and m[1][0] == "B" and len(m[1]) == 6:
            nome = m[1]
            mod = float(m[3])
            ang = float(L[k + 1].split()[1])
            out.setdefault(nome, (mod, ang))
        if L[k].startswith("Output for steady-state phasor switch currents"):
            break
    return out


for item in ("I", "II"):
    m = mapa_fases(DRAW[item].with_suffix(".atp"), SCRIPT[item].with_suffix(".atp"))
    fd, fs = fasores(DRAW[item]), fasores(SCRIPT[item].with_suffix(".lis"))
    dmod, dang, n = 0.0, 0.0, 0
    for no, (mod, ang) in fs.items():
        nd = no[:-1] + m[no[-1]]
        if nd in fd:
            n += 1
            dmod = max(dmod, abs(fd[nd][0] - mod) / max(mod, 1))
            dang = max(dang, abs((fd[nd][1] - ang + 180) % 360 - 180))
    print(f"item {item}: {n} nos de barra comparados (de {len(fs)}); dif. max. de modulo {dmod:.2e} (relativa), "
          f"de angulo {dang:.2e} graus")
