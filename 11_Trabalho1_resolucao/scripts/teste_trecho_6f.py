"""Teste de sanidade de um trecho JMarti de 6 fases isolado: circuito 2 alimentado por fonte ideal 1 pu
(500 kV) numa ponta e aberto na outra; circuito 1 aberto nas duas pontas. Mede a tensao induzida no circuito 1
em regime (ultimo ciclo). Esperado: poucos centesimos de pu.

Uso: from teste_trecho_6f import testar; testar(pch, "nome")
"""
from __future__ import annotations

import re
from pathlib import Path

from atp_run import rodar
from pl4 import ler_pl4

V = 408248.29
PASTA = Path(r"C:\ATP\work\T1\lcc\teste")


def testar(pch: Path, nome: str, tmax: float = 0.2) -> dict:
    pasta = PASTA / nome
    pasta.mkdir(parents=True, exist_ok=True)
    nos = {1: ("C1INA ", "C1OUA "), 2: ("C1INB ", "C1OUB "), 3: ("C1INC ", "C1OUC "),
           4: ("FONTEA", "C2OUA "), 5: ("FONTEB", "C2OUB "), 6: ("FONTEC", "C2OUC ")}
    corpo = []
    for l in Path(pch).read_text("latin1").splitlines():
        m = re.match(r"^-(\d)IN_00\dOUT00\d(.*)$", l)
        if m:
            p = int(m[1])
            l = f"-{p}{nos[p][0]}{nos[p][1]}{m[2]}"
        corpo.append(l)
    L = ["BEGIN NEW DATA CASE", "   2.E-6" + f"{tmax:>8.6g}", "     100       5       0       0       1       0       0       1",
         "/BRANCH"] + corpo
    L += ["/SOURCE"]
    for f, ang in zip("ABC", (0.0, -120.0, 120.0)):
        L.append(f"14FONTE{f}  {V:>10.2f}{60.0:>10.1f}{ang:>10.1f}{'':>20s}{-1.0:>10.1f}{1.0:>10.1f}")
    L += ["/OUTPUT", "  C1INAC1INBC1INCC1OUAC1OUBC1OUCC2OUAC2OUBC2OUC".replace("C1INA", "C1INA ")
          .replace("C1INB", "C1INB ").replace("C1INC", "C1INC ").replace("C1OUA", "C1OUA ")
          .replace("C1OUB", "C1OUB ").replace("C1OUC", "C1OUC ").replace("C2OUA", "C2OUA ")
          .replace("C2OUB", "C2OUB ").replace("C2OUC", "C2OUC "),
          "BLANK BRANCH", "BLANK SWITCH", "BLANK SOURCE", "BLANK OUTPUT", "BLANK PLOT", "BEGIN NEW DATA CASE", "BLANK"]
    atp = pasta / f"{nome}.atp"
    atp.write_text("\r\n".join(L) + "\r\n", encoding="latin1")
    t, s, _ = ler_pl4(rodar(atp))
    fim = t >= tmax - 1 / 60
    return {n: round(float(abs(v[fim]).max()) / V, 4) for n, v in s.items()}
