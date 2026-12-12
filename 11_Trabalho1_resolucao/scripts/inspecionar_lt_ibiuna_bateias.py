"""Levanta como a LT Ibiuna (B0122) - Bateias (B0895) esta modelada num .atp gerado pelo ATPDraw.

Para cada bloco LCC/JMarti cujo comentario cita "122 -> 895":
  - circuito (comentario), comprimento (cartao de frequencia comentado), condutores (cartoes de geometria)
  - nos de cada modo (-1/-2/-3), que dao a conexao fisica e a rotacao de fases (transposicao)
Depois lista todo cartao (fora dos blocos JMarti) que cita algum no da cadeia: chaves, ramos, fontes, saidas.

Uso: python inspecionar_lt_ibiuna_bateias.py arquivo.atp [...]
"""
import re
import sys
from pathlib import Path


def blocos_jmarti(linhas):
    """Devolve lista de dicts, um por bloco LCC punched (comeca no comentario 'C <de> -> <para>')."""
    blocos = []
    atual = None
    for i, l in enumerate(linhas):
        m = re.match(r"^C (\d+) -> (\d+), circuit (\d+);(.*)", l)
        if m:
            atual = {"ini": i + 1, "de": m[1], "para": m[2], "circ": m[3], "desc": m[4].strip(),
                     "cond": [], "comp_km": None, "modos": []}
            blocos.append(atual)
            continue
        if atual is None:
            continue
        # cartoes de condutor comentados: "C   1.3156.0964257 4  2.576 -7.2714 32.4386 12.8886"
        if re.match(r"^C\s+\d+\.?\d*\s*\.\d+", l) and len(atual["modos"]) == 0 and "1.E3" not in l:
            atual["cond"].append(l[1:].rstrip())
        m = re.match(r"^C\s+[\d.E+]+\s+([\d.E+-]+)\s+([\d.]+)\s+\d+\s*$", l)
        if m and atual["comp_km"] is None:
            atual["comp_km"] = float(m[2])
        m = re.match(r"^-(\d)(.{6})(.{6})", l)
        if m:
            atual["modos"].append((int(m[1]), m[2].strip(), m[3].strip(), i + 1))
    return [b for b in blocos if b["modos"]]


def main(arquivos):
    for arq in arquivos:
        linhas = Path(arq).read_bytes().decode("latin1").splitlines()
        print("=" * 100)
        print(arq)
        bl = [b for b in blocos_jmarti(linhas) if {b["de"], b["para"]} == {"122", "895"}]
        nos = set()
        for b in bl:
            pares = sorted(b["modos"])
            fases = ", ".join(f"{a}->{c}" for _, a, c, _ in pares)
            print(f"  circ {b['circ']}  {b['comp_km']} km  (linha {b['ini']})  {fases}")
            for _, a, c, _ in pares:
                nos.add(a[:-1] if a[-1] in "ABC" else a)
                nos.add(c[:-1] if c[-1] in "ABC" else c)
        if bl:
            print("  condutores do 1o bloco (fase, Rin, Rout?, tipo, R, Horiz, Vtower, Vmid ...):")
            for c in bl[0]["cond"]:
                print("    ", c)
            total = {}
            for b in bl:
                total[b["circ"]] = total.get(b["circ"], 0) + (b["comp_km"] or 0)
            print("  comprimento total por circuito:", total)
        print("  nos da cadeia:", sorted(nos))
        print("  outros cartoes que citam esses nos:")
        for i, l in enumerate(linhas):
            if l.startswith("C") or re.match(r"^-\d", l):
                continue
            if any(n in l for n in nos if n not in ("B0122", "B0895")) or (
                    ("B0895" in l or "B0122" in l) and not l.startswith("$")):
                print(f"    {i + 1:6d}: {l.rstrip()}")


if __name__ == "__main__":
    main(sys.argv[1:])
