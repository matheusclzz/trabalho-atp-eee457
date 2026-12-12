"""Tabela comparativa dos casos ja rodados (le os CSVs de caso_<X>/). Gera comparativo.csv e comparativo.md.

Uso: python comparar_casos.py A B [C ...]
"""
import csv
import sys
from pathlib import Path

RES = Path(__file__).resolve().parent.parent


def ler(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fases(linhas, no, col):
    return [float(next(x for x in linhas if x["no"] == no and x["fase"] == f)[col]) for f in "ABC"]


def main(casos):
    linhas = []
    for c in casos:
        d = RES / f"caso_{c}"
        r1, v1, r2 = ler(d / f"{c}_I_resumo.csv"), ler(d / f"{c}_I_varredura.csv"), ler(d / f"{c}_II_picos.csv")
        ind = [max(float(x[f"induzida_VFIM{f}"]) for x in v1) for f in "ABC"]
        item = {
            "caso": c,
            "I: pico max terminal aberto (A/B/C)": fases(r1, "VFIM", "pico_max_pu"),
            "I: pico medio terminal aberto (A/B/C)": fases(r1, "VFIM", "pico_medio_pu"),
            "I: pico max terminal fonte (A/B/C)": fases(r1, "X0044", "pico_max_pu"),
            "I: pico max meio do C2 em operacao (A/B/C)": fases(r1, "C2J2", "pico_max_pu"),
            "I: induzida no C1 desligado, antes do fechamento (A/B/C)": ind,
            "II: terminais C1 Ibiuna durante a falta (A/B/C)": fases(r2, "VFIM", "pico_falta_pu"),
            "II: terminais C1 Ibiuna na abertura 120-160 ms (A/B/C)": fases(r2, "VFIM", "pico_abertura_pu"),
            "II: terminais C1 Bateias na abertura 120-160 ms (A/B/C)": fases(r2, "X0044", "pico_abertura_pu"),
            "II: C2 meio durante a falta (A/B/C)": fases(r2, "C2J2", "pico_falta_pu"),
            "II: C2 meio na abertura (A/B/C)": fases(r2, "C2J2", "pico_abertura_pu"),
            "II: C1 desligado, carga residual CC 140-160 ms (A/B/C)": fases(r2, "VFIM", "cc_140_160ms_pu"),
            "II: C1 desligado, inducao 60 Hz pelo C2, 200-250 ms (A/B/C)": fases(r2, "VFIM", "ind60hz_200_250ms_pu"),
        }
        linhas.append(item)
    chaves = [k for k in linhas[0] if k != "caso"]
    with open(RES / "comparativo.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["grandeza (pu)"] + casos)
        for k in chaves:
            w.writerow([k] + [" / ".join(f"{v:.3f}" for v in l[k]) for l in linhas])
    md = ["| grandeza (pu, pico fase-terra) | " + " | ".join(f"Caso {c}" for c in casos) + " |",
          "|---|" + "---|" * len(casos)]
    for k in chaves:
        md.append(f"| {k} | " + " | ".join(" / ".join(f"{v:.3f}" for v in l[k]) for l in linhas) + " |")
    (RES / "comparativo.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1:])
