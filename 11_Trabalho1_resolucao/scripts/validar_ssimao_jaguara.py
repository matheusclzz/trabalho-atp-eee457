"""Etapa 2: validacao da cadeia ATPDraw -> tpbigm -> .pl4 -> Python.

Exemplo do professor (pasta 10): energizacao da LT 500 kV S. Simao - Jaguara.
  Caso A: fecha em S. Simao (SSIM -> SSLT), terminal aberto JAABR.
  Caso B: fecha em Jaguara (JAGU -> JALT), terminal aberto SSABR.
Os dois casos estao no mesmo .atp (circuitos independentes); disjuntores fecham em 16,67 ms.

Uso: python validar_ssimao_jaguara.py C:/ATP/work/validacao/STB65_energ_SSimao_Jaguara.pl4
"""
import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pl4 import ler_pl4

VBASE = 408248.29  # 1 pu = pico fase-terra de 500 kV
SAIDA = Path(__file__).resolve().parent.parent / "validacao_SSimao_Jaguara"

REFERENCIA = {  # PDF do professor (pasta 10), pu
    ("A", "JAABR"): (2.26, 2.20, 2.16),
    ("B", "SSABR"): (2.57, 1.93, 2.16),
}
NOS = {
    "A": {"fonte": "SSIM", "aberto": "JAABR"},
    "B": {"fonte": "JAGU", "aberto": "SSABR"},
}


def main(arq_pl4: str) -> int:
    t, s, info = ler_pl4(arq_pl4)
    SAIDA.mkdir(parents=True, exist_ok=True)
    linhas = []
    ok = True
    for caso, nos in NOS.items():
        for papel, no in nos.items():
            ref = REFERENCIA.get((caso, no))
            for k, fase in enumerate("ABC"):
                v = s[f"v:{no}{fase}"]
                i = abs(v).argmax()
                pu = abs(v[i]) / VBASE
                linha = {
                    "caso": caso, "terminal": papel, "no": no + fase, "fase": fase,
                    "pico_V": round(float(v[i]), 1), "pico_pu": round(pu, 3),
                    "t_pico_ms": round(t[i] * 1e3, 3),
                    "ref_pu": ref[k] if ref else "",
                }
                if ref:
                    dif = round(pu, 2) - ref[k]
                    linha["dif_pu"] = round(dif, 3)
                    ok &= abs(dif) <= 0.01
                linhas.append(linha)

    campos = ["caso", "terminal", "no", "fase", "pico_V", "pico_pu", "t_pico_ms", "ref_pu", "dif_pu"]
    with open(SAIDA / "picos_validacao.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)

    for caso, nos in NOS.items():
        fig, eixos = plt.subplots(2, 1, figsize=(9, 6.5), sharex=True)
        for ax, (papel, no) in zip(eixos, nos.items()):
            for fase, cor in zip("ABC", ("tab:red", "tab:green", "tab:blue")):
                ax.plot(t * 1e3, s[f"v:{no}{fase}"] / VBASE, color=cor, lw=0.9, label=f"fase {fase}")
            ax.set_ylabel("tensão (pu)")
            ax.set_title(f"Caso {caso}: terminal {papel} ({no})")
            ax.grid(alpha=0.3)
            ax.legend(loc="upper right", fontsize=8)
        eixos[-1].set_xlabel("tempo (ms)")
        fig.tight_layout()
        fig.savefig(SAIDA / f"caso_{caso}_tensoes.png", dpi=130)
        plt.close(fig)

    print(f"dt = {info['dt']:.3g} s, {info['npontos']} pontos, {info['nvar']} variaveis")
    print(f"{'caso':4} {'terminal':8} {'no':7} {'pico pu':>8} {'ref':>6} {'t (ms)':>8}")
    for l in linhas:
        print(f"{l['caso']:4} {l['terminal']:8} {l['no']:7} {l['pico_pu']:8.3f} {str(l['ref_pu']):>6} {l['t_pico_ms']:8.2f}")
    print("VALIDACAO:", "OK" if ok else "NAO BATE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
