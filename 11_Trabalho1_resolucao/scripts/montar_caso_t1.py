"""Monta os casos do Trabalho 1 a partir do stb65_3.atp da Ana (rede STB-65 completa).

Troca os 2 x 4 LCCs trifasicos da LT Ibiuna (B0122) - Bateias (B0895) por 4 trechos JMarti de 6 fases
(os dois circuitos no mesmo LCC => acoplamento mutuo), comprimentos 55-110-110-55 km (1/6-1/3-1/3-1/6).

Posicoes no LCC: 1-3 = circuito 1, 4-6 = circuito 2 (a geometria vem de `conds`).
Transposicao: em cada trecho, a posicao p recebe a fase ROT[trecho][p] (troca de ligacao entre trechos).

Nos:
  circuito 1: VFIM (Ibiuna) -> C1J1 -> C1J2 (meio, 165 km) -> C1J3 -> X0044 (Bateias)
  circuito 2: B0122 -> C2J1 -> C2J2 (meio) -> C2J3 -> B0895

Modos:
  "I"  energizacao: circuito 2 em operacao; circuito 1 aberto em Ibiuna (VFIM solto) e
       disjuntor B0895 -> X0044 fechando em t_fecha (3 polos simultaneos).
  "II" curto: os dois circuitos em operacao (disjuntores B0122-VFIM e B0895-X0044 fechados desde o regime);
       curto fase-terra franco na fase `fase_curto` do circuito 1 no meio (C1J2) em t_curto;
       disjuntores dos dois terminais do circuito 1 abrem em t_abre (no 1o zero de corrente apos t_abre).
"""
from __future__ import annotations

import re
from pathlib import Path

from lcc_jmarti import Condutor, deslocar, rodar_bergeron, rodar_jmarti, torre_E3

BASE = Path(r"C:\ATP\work\T1\ana\stb65_3.atp")
PASTA_LCC = Path(r"C:\ATP\work\T1\lcc")
TRECHOS_KM = (55.0, 110.0, 110.0, 55.0)

ROT_DIRETA = ("ABC", "BCA", "CAB", "ABC")   # mesmo ciclo do arquivo da Ana
ROT_INVERSA = ("ABC", "CAB", "BCA", "ABC")

NOS_C1 = ("VFIM", "C1J1", "C1J2", "C1J3", "X0044")
NOS_C2 = ("B0122", "C2J1", "C2J2", "C2J3", "B0895")
SAIDAS_PADRAO = ("VFIM", "X0044", "C1J2", "B0122", "B0895", "C2J2")


def corredor_2xE3() -> list[Condutor]:
    t = torre_E3()
    c = deslocar(t, -20.0, 0) + deslocar(t, 20.0, 3)
    return [x for x in c if x.fase] + [x for x in c if not x.fase]


def preparar_pch(conds: list[Condutor], tag: str, modelo: str = "jmarti") -> dict[float, Path]:
    """Roda o JMARTI SETUP (ou Bergeron) uma vez por comprimento (reaproveita se ja existir)."""
    out = {}
    rodar_modelo = rodar_jmarti if modelo == "jmarti" else rodar_bergeron
    for km in sorted(set(TRECHOS_KM)):
        p = PASTA_LCC / f"{tag}_{int(km)}km.pch"
        if not p.exists():
            p = rodar_modelo(conds, km, PASTA_LCC, f"{tag}_{int(km)}km")
        out[km] = p
    return out


def _no(base: str, fase: str) -> str:
    nome = base + fase
    assert len(nome) <= 6, nome
    return nome.ljust(6)


def _trecho(pch: Path, k: int, rot1: str, rot2: str, comentario: str) -> list[str]:
    nomes = {}
    for p in range(3):
        nomes[p + 1] = (_no(NOS_C1[k], rot1[p]), _no(NOS_C1[k + 1], rot1[p]))
        nomes[p + 4] = (_no(NOS_C2[k], rot2[p]), _no(NOS_C2[k + 1], rot2[p]))
    out = [f"C {comentario}"]
    for linha in pch.read_text("latin1").splitlines():
        m = re.match(r"^-(\d)IN_00\dOUT00\d(.*)$", linha)
        if m:
            p = int(m[1])
            linha = f"-{p}{nomes[p][0]}{nomes[p][1]}{m[2]}"
        out.append(linha)
    return out


def _chave(n1: str, n2: str, tf: float, ta: float, saida: int = 0) -> str:
    return f"  {n1:6s}{n2:6s}{tf:>10.6g}{ta:>10.6g}" + " " * 45 + str(saida)


def montar(nome: str, pasta: Path, pch: dict[float, Path], rot1=ROT_DIRETA, rot2=ROT_DIRETA,
           modo: str = "I", t_fecha: float = 0.001, t_curto: float = 0.020, t_abre: float = 0.120,
           fase_curto: str = "A", tmax: float = 0.1, iplot: int = 1,
           saidas: tuple[str, ...] = SAIDAS_PADRAO, descricao: str = "") -> Path:
    pasta.mkdir(parents=True, exist_ok=True)
    linhas = BASE.read_bytes().decode("latin1").split("\r\n")

    # 1) cartoes de controle (Tmax e IPLOT)
    assert linhas[11].startswith("   2.E-6") and linhas[12].startswith("   10000")
    linhas[11] = linhas[11][:8] + f"{tmax:>8.6g}" + linhas[11][16:]
    linhas[12] = linhas[12][:8] + f"{iplot:>8d}" + linhas[12][16:]

    # 2) LT 122-895: troca os 8 blocos trifasicos pelos 4 de 6 fases
    ini = next(i for i, l in enumerate(linhas) if l.startswith("C 122 -> 895"))
    fim = next(i for i, l in enumerate(linhas) if l.startswith("/SWITCH"))
    assert sum(1 for l in linhas[ini:fim] if l.startswith("C 122 -> 895")) == 8
    novo = []
    for k, km in enumerate(TRECHOS_KM):
        novo += _trecho(pch[km], k, rot1[k], rot2[k],
                        f"LT 122-895 6 fases, trecho {k + 1}, {km:g} km, C1 {rot1[k]} C2 {rot2[k]} {descricao}")
    linhas = linhas[:ini] + novo + linhas[fim:]

    # 3) chaves: substitui as do stb65_3 (B0895 -> X0044)
    i_sw = next(i for i, l in enumerate(linhas) if l.startswith("/SWITCH"))
    i_src = next(i for i, l in enumerate(linhas) if l.startswith("/SOURCE"))
    if modo == "I":
        chaves = [_chave(f"B0895{f}", f"X0044{f}", t_fecha, 1e3) for f in "ABC"]
    elif modo == "II":
        chaves = [_chave(f"B0122{f}", f"VFIM{f}", -1.0, t_abre) for f in "ABC"]
        chaves += [_chave(f"B0895{f}", f"X0044{f}", -1.0, t_abre) for f in "ABC"]
        chaves += [_chave(f"C1J2{fase_curto}", "", t_curto, 1e3, saida=1)]
    else:
        raise ValueError(modo)
    linhas = linhas[:i_sw + 1] + ["C < n 1>< n 2>< Tclose ><Top/Tde ><   Ie   ><Vf/CLOP ><  type  >"] + chaves + linhas[i_src:]

    # 4) saidas: so os nos de interesse (deixa o .pl4 pequeno com iplot = 1)
    i_out = next(i for i, l in enumerate(linhas) if l.startswith("/OUTPUT"))
    i_bl = next(i for i, l in enumerate(linhas) if i > i_out and l.startswith("BLANK"))  # BLANK BRANCH...
    nos = [_no(b, f) for b in saidas for f in "ABC"]
    cartoes = ["  " + "".join(nos[i:i + 13]).rstrip() for i in range(0, len(nos), 13)]
    linhas = linhas[:i_out + 1] + cartoes + linhas[i_bl:]

    destino = pasta / f"{nome}.atp"
    destino.write_bytes("\r\n".join(linhas).encode("latin1"))
    return destino
