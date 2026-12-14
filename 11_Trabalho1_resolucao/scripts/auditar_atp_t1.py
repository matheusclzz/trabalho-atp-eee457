"""Auditoria dos .atp do Trabalho 1 (revisao de 13/12/2026).

Para cada caso (pasta ../caso_<X>/) e para os .atp do ATPDraw (../atpdraw/), confere:
  1. cartoes de controle: dT e Tmax;
  2. chaves: nos, instantes de fechamento/abertura e a chave de curto;
  3. LT 122-895: 4 trechos de 6 fases, com comprimentos 55/110/110/55 km (bloco igual ao .pch do comprimento)
     e a fase da rede ligada a cada condutor em cada trecho (transposicao) para os dois circuitos;
  4. o restante da rede igual ao stb65_3.atp da Ana (base), descontados LT, chaves e saidas.
Saida: ../auditoria_atp.md
"""
from __future__ import annotations

import re
from pathlib import Path

from montar_caso_t1 import ROT_DIRETA, ROT_INVERSA, TRECHOS_KM

RES = Path(__file__).resolve().parent.parent
BASE = Path(r"C:\ATP\work\T1\ana\stb65_3.atp")
LCC = Path(r"C:\ATP\work\T1\lcc")
CASOS = {
    "A": (ROT_DIRETA, ROT_DIRETA, "corr_2xe3", "JMarti"),
    "B": (ROT_DIRETA, ROT_INVERSA, "corr_2xe3", "JMarti"),
    "C_A": (ROT_DIRETA, ("CBA", "ACB", "BAC", "CBA"), "cdv4", "JMarti"),
    "C_B": (ROT_DIRETA, ("CBA", "BAC", "ACB", "CBA"), "cdv4", "JMarti"),
    "A_berg": (ROT_DIRETA, ROT_DIRETA, "berg_corr_2xe3", "Bergeron"),
    "D": (ROT_DIRETA, ROT_DIRETA, "berg_corr_2xcsh7", "Bergeron"),
    # sensibilidade ao modelo (13/12/2026)
    "B_berg": (ROT_DIRETA, ROT_INVERSA, "berg_corr_2xe3", "Bergeron"),
    "C_A_berg": (ROT_DIRETA, ("CBA", "ACB", "BAC", "CBA"), "berg_cdv4", "Bergeron"),
    "C_B_berg": (ROT_DIRETA, ("CBA", "BAC", "ACB", "CBA"), "berg_cdv4", "Bergeron"),
}


def linhas(p: Path) -> list[str]:
    return p.read_bytes().decode("latin1").splitlines()


def controle(L):
    i = next(k for k, l in enumerate(L) if l.startswith("C  dT  >< Tmax"))
    c = L[i + 1]
    return float(c[0:8]), float(c[8:16])


def chaves(L):
    i = L.index("/SWITCH")
    out = []
    for l in L[i + 1:]:
        if l.startswith("/") or l.startswith("BLANK"):
            break
        if l.startswith("C"):
            continue
        out.append((l[2:8].strip(), l[8:14].strip(), float(l[14:24]), float(l[24:34]), l[79:80]))
    return out


def blocos_lt(L):
    """Lista de trechos de 6 fases: {condutor: (no_k, no_m)} e as linhas do bloco (sem os nomes)."""
    trechos, cur = [], None
    for l in L:
        m = re.match(r"^-([1-6])(\S{1,6}\s*)(\S{1,6}\s*)", l[:14] + "  ")
        if m and l.rstrip().endswith(" 6"):
            k = int(m[1])
            if k == 1:
                cur = {}
                trechos.append(cur)
            cur[k] = (l[2:8].strip(), l[8:14].strip())
    return trechos


def corpo_sem_nomes(bloco_linhas):
    return [re.sub(r"^-(\d)\S{0,6}\s*\S{0,6}\s*", r"-\1", l) for l in bloco_linhas]


def extrair_blocos_texto(L):
    """Linhas de cada trecho, a partir do .pch embutido (entre o comentario do trecho e o proximo)."""
    idx = [k for k, l in enumerate(L) if l.startswith("C LT 122-895 6 fases, trecho")]
    fim = next(k for k, l in enumerate(L) if l.startswith("/SWITCH"))
    return [L[a + 1:(idx[n + 1] if n + 1 < len(idx) else fim)] for n, a in enumerate(idx)]


def fase_por_condutor(trechos, cond, raiz_ini):
    """Letra da rede em cada condutor de cada trecho, seguindo os nos (letra do no = fase da rede)."""
    return ["".join(t[c][0][-1] for c in cond) for t in trechos]


def fora_da_lt(L):
    """Rede sem a LT 122-895, sem chaves, sem saidas e sem comentarios."""
    out, pular = [], False
    i_sw = L.index("/SWITCH")
    i_src = next(k for k, l in enumerate(L) if l.startswith("/SOURCE"))
    for k, l in enumerate(L):
        if i_sw <= k < i_src:
            continue
        if l.startswith("C 122 -> 895") or l.startswith("C LT 122-895 6 fases"):
            pular = True
        elif pular and (l.startswith("C ") and "->" in l or l.startswith("/")):
            pular = False
        if pular or l.startswith("C"):
            continue
        if l.startswith("   2.E-6") or l.startswith("   10000"):
            continue  # cartoes de controle (Tmax e IPLOT mudam de proposito; conferidos a parte)
        out.append(l)
    i_out = next(k for k, l in enumerate(out) if l.startswith("/OUTPUT"))
    i_bl = next(k for k, l in enumerate(out) if k > i_out and l.startswith("BLANK"))
    return out[:i_out + 1] + out[i_bl:]


def main():
    rel = ["# Auditoria dos .atp do Trabalho 1", "",
           "Gerado por `scripts/auditar_atp_t1.py`. Letras = fase da rede ligada a cada condutor "
           "(C1 = condutores 1-2-3, C2 = 4-5-6), trechos a->d a partir de Ibiuna.", ""]
    base = fora_da_lt(linhas(BASE))
    problemas = 0
    for caso, (r1, r2, tag, modelo) in CASOS.items():
        for item, arq in (("I", f"T1_{caso}_I_030p0ms.atp"), ("II", f"T1_{caso}_II_FTA.atp")):
            p = RES / f"caso_{caso}" / arq
            L = linhas(p)
            dt, tmax = controle(L)
            sw = chaves(L)
            tr = blocos_lt(L)
            c1 = fase_por_condutor(tr, (1, 2, 3), "VFIM")
            c2 = fase_por_condutor(tr, (4, 5, 6), "B0122")
            nos1 = [t[1][0][:-1] for t in tr] + [tr[-1][1][1][:-1]]
            nos2 = [t[4][0][:-1] for t in tr] + [tr[-1][4][1][:-1]]
            ok_rot = tuple(c1) == tuple(r1) and tuple(c2) == tuple(r2)
            # bloco de cada trecho igual ao .pch do comprimento (ignorando nomes de no)
            ok_pch = True
            for km, bl in zip(TRECHOS_KM, extrair_blocos_texto(L)):
                pch = [l for l in linhas(LCC / f"{tag}_{int(km)}km.pch")]
                a = [l for l in corpo_sem_nomes(bl) if l.strip()]
                b = [l for l in corpo_sem_nomes(pch) if l.strip()]
                ok_pch &= a == b
            ok_rede = fora_da_lt(L) == base
            if item == "I":
                esperado = [("B0895" + f, "X0044" + f, 0.03, 1000.0, "0") for f in "ABC"]
                ok_sw = sw == esperado and tmax == 0.1
            else:
                esperado = ([("B0122" + f, "VFIM" + f, -1.0, 0.12, "0") for f in "ABC"]
                            + [("B0895" + f, "X0044" + f, -1.0, 0.12, "0") for f in "ABC"]
                            + [("C1J2A", "", 0.02, 1000.0, "1")])
                ok_sw = sw == esperado and tmax == 0.25
            ok = ok_rot and ok_pch and ok_rede and ok_sw and dt == 2e-6 and len(tr) == 4
            problemas += not ok
            rel += [f"## {caso} - item {item} ({modelo}) {'OK' if ok else 'PROBLEMA'}", "",
                    f"- dT = {dt:g} s, Tmax = {tmax:g} s; trechos de 6 fases: {len(tr)}",
                    f"- nos C1: {' -> '.join(nos1)}; nos C2: {' -> '.join(nos2)}",
                    f"- transposicao C1: {'/'.join(c1)} (esperado {'/'.join(r1)}); "
                    f"C2: {'/'.join(c2)} (esperado {'/'.join(r2)}) -> {'ok' if ok_rot else 'DIFERENTE'}",
                    f"- blocos iguais aos .pch {tag}_55/110/110/55 km: {'sim' if ok_pch else 'NAO'}",
                    f"- restante da rede igual ao stb65_3 da Ana: {'sim' if ok_rede else 'NAO'}",
                    "- chaves: " + "; ".join(f"{a}-{b or 'terra'} fecha {tf:g} abre {ta:g}" for a, b, tf, ta, _ in sw)
                    + f" -> {'ok' if ok_sw else 'DIFERENTE'}", ""]
    rel.insert(4, f"**Resultado: {12 - problemas} de 12 arquivos sem problema.**\n")
    (RES / "auditoria_atp.md").write_text("\n".join(rel), encoding="utf-8")
    print("\n".join(rel))


if __name__ == "__main__":
    main()
