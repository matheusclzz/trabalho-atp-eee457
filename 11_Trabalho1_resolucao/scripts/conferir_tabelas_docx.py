"""Revisao final (13/12/2026): confere cada numero das Tabelas 7-10, 12 e 13 do .docx contra os .pl4.
Recalcula os valores com precisao total e compara com o arredondamento usado no Word (2 ou 3 casas).
Uso: python conferir_tabelas_docx.py"""
import re
import zipfile
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import numpy as np

from pl4 import ler_pl4
from sensibilidade_C_bergeron import TF, V, W, amp60, pk

RES = Path(__file__).resolve().parent.parent


def exatos(c):
    pic = {n: np.zeros((34, 3)) for n in ("VFIM", "X0044", "C2J2")}
    ind = np.zeros((34, 3))
    for k, tf in enumerate(TF):
        nome = f"T1_{c}_I_{tf * 1e3:05.1f}ms".replace(".", "p")
        t, s, _ = ler_pl4(W / f"{c}_I" / nome / f"{nome}.pl4")
        for n in pic:
            pic[n][k] = [pk(t, s[f"v:{n}{f}"]) / V for f in "ABC"]
        ind[k] = [pk(t, s[f"v:VFIM{f}"], None, tf) / V for f in "ABC"]
    t, s, _ = ler_pl4(W / f"{c}_II" / f"T1_{c}_II_FTA.pl4")
    j = lambda n, a, b: [pk(t, s[f"v:{n}{f}"], a, b) / V for f in "ABC"]
    return {
        "aberto, pior": pic["VFIM"].max(0), "aberto, média": pic["VFIM"].mean(0),
        "fonte": pic["X0044"].max(0), "C2 em operação": pic["C2J2"].max(0), "induzida antes": ind.max(0),
        "Ibiúna durante": j("VFIM", .02, .12), "Ibiúna abertura": j("VFIM", .12, .16),
        "Bateias abertura": j("X0044", .12, .16), "C2 antes": j("C2J2", 0, .02),
        "C2 durante": j("C2J2", .02, .12), "C2 abertura": j("C2J2", .12, .16),
        "residual": [float(np.mean(s[f"v:VFIM{f}"][(t >= .14) & (t < .16)])) / V for f in "ABC"],
        "60 Hz": [amp60(t, s[f"v:VFIM{f}"]) / V for f in "ABC"],
    }


ROTULOS = [("pior caso", "Terminal aberto", "aberto, pior"), ("média no ciclo", "", "aberto, média"),
           ("Terminal fonte", "", "fonte"), ("em operação", "", "C2 em operação"),
           ("antes do fechamento", "", "induzida antes"), ("durante a falta", "Ibiúna", "Ibiúna durante"),
           ("Ibiúna na abertura", "", "Ibiúna abertura"), ("Bateias na abertura", "", "Bateias abertura"),
           ("antes da falta", "", "C2 antes"), ("circuito 2", "durante a falta", "C2 durante"),
           ("circuito 2 na abertura", "", "C2 abertura"), ("carga residual", "", "residual"),
           ("60 Hz", "", "60 Hz")]
TAB = {"Tabela 7.": ("A", "B"), "Tabela 8.": ("A", "B"), "Tabela 9.": ("C_A", "C_B"),
       "Tabela 10.": ("C_A", "C_B"), "Tabela 12.": ("A_berg", "D")}


def chave(rot):
    if "circuito 2" in rot and "durante a falta" in rot:
        return "C2 durante"
    for a, b, k in ROTULOS:
        if a in rot and (not b or b in rot):
            if k == "Ibiúna durante" and "circuito 2" in rot:
                continue
            return k
    return None


def arred(x, casas):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-casas), ROUND_HALF_UP)


def main():
    z = zipfile.ZipFile(RES / "Trabalho1_Transitorios_Ibiuna_Bateias.docx").read("word/document.xml").decode()
    ex = {c: exatos(c) for c in ("A", "B", "C_A", "C_B", "A_berg", "D")}
    n = erros = 0
    for m in re.finditer(r"<w:tbl>.*?</w:tbl>", z, re.S):
        after = z[m.end():m.end() + 3000]
        cap = "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", re.search(r"<w:p[ >].*?</w:p>", after, re.S).group()))
        tab = next((k for k in TAB if cap.startswith(k)), None)
        linhas = [["".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", tc)) for tc in re.findall(r"<w:tc>.*?</w:tc>", tr, re.S)]
                  for tr in re.findall(r"<w:tr[ >].*?</w:tr>", m.group(), re.S)]
        if tab:
            for cel in linhas[1:]:
                k = chave(cel[0])
                if k is None:
                    print("  rotulo nao mapeado:", tab, cel[0]); continue
                for caso, txt in zip(TAB[tab], cel[1:]):
                    for f, (v, e) in enumerate(zip(txt.split("/"), ex[caso][k])):
                        v = v.strip().replace(",", ".")
                        casas = len(v.split(".")[1]) if "." in v else 0
                        ok = Decimal(v) == arred(e, casas) or (casas == 0 and abs(e) < 0.01)
                        n += 1
                        if not ok:
                            erros += 1
                            print(f"  DIVERGE {tab} {caso} {k} fase {'ABC'[f]}: Word {v}, exato {e:.5f}")
        elif cap.startswith("Tabela 13."):
            mapa = {"A:": "A", "B:": "B", "C: CDV4, transposição de A": "C_A", "C: CDV4, transposição de B": "C_B",
                    "A-Bergeron": "A_berg", "D:": "D"}
            for cel in linhas[1:]:
                caso = next(v for k, v in mapa.items() if cel[0].startswith(k))
                for txt, k in zip(cel[1:4], ("C2 durante", "induzida antes", "60 Hz")):
                    v = txt.replace(",", ".")
                    casas = len(v.split(".")[1])
                    n += 1
                    if Decimal(v) != arred(max(ex[caso][k]), casas):
                        erros += 1
                        print(f"  DIVERGE Tabela 13 {caso} {k}: Word {v}, exato {max(ex[caso][k]):.4f}")
    print(f"{n} numeros conferidos, {erros} divergencias")


if __name__ == "__main__":
    main()
