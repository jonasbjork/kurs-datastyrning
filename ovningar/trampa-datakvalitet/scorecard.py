"""Steg 3: Mät datakvaliteten och skapa ett scorecard.

Skriptet kör alla regler i regler.py och räknar ut kvalitetsnivån för
varje regel med formeln från DMBOK:

    giltig nivå = (antal tester - antal avvikelser) / antal tester

Resultatet skrivs ut i terminalen och sparas i resultat/scorecard.md.
Skriptet ritar också ett Pareto-diagram över avvikelserna.

Användning: python scorecard.py [kundfil] [orderfil]
"""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from regler import REGLER, las_csv

RESULTAT = Path(__file__).resolve().parent / "resultat"


def mat(tabeller):
    rader = []
    for regel in REGLER:
        df = tabeller[regel.tabell]
        resultat = regel.kontroll(df)
        if resultat is None:
            print(f"Hoppar över {regel.namn}: regeln är inte skriven än")
            continue
        tester = len(df)
        avvikelser = int((~resultat.fillna(False).astype(bool)).sum())
        niva = 100 * (tester - avvikelser) / tester
        rader.append(dict(regel=regel.namn, tabell=regel.tabell, dimension=regel.dimension,
                          tester=tester, avvikelser=avvikelser, niva=niva, troskel=regel.troskel,
                          status="OK" if niva >= regel.troskel else "UNDER"))
    return rader


def skriv_scorecard(rader, fil):
    rubrik = "| Regel | Tabell | Dimension | Tester | Avvikelser | Nivå | Tröskel | Status |"
    linjer = [rubrik, "|---|---|---|---:|---:|---:|---:|---|"]
    for r in rader:
        linjer.append(f"| {r['regel']} | {r['tabell']} | {r['dimension']} | {r['tester']} | "
                      f"{r['avvikelser']} | {r['niva']:.1f} % | {r['troskel']:.1f} % | {r['status']} |")
    text = "# Scorecard för datakvalitet\n\n" + "\n".join(linjer) + "\n"
    fil.write_text(text, encoding="utf-8")
    print(text)


def rita_pareto(rader, fil):
    rader = sorted([r for r in rader if r["avvikelser"] > 0], key=lambda r: r["avvikelser"], reverse=True)
    if not rader:
        return
    namn = [r["regel"] for r in rader]
    antal = [r["avvikelser"] for r in rader]
    totalt = sum(antal)
    kumulativ, summa = [], 0
    for a in antal:
        summa += a
        kumulativ.append(100 * summa / totalt)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(namn, antal, color="#4C72B0")
    ax.set_ylabel("Antal avvikelser")
    ax.tick_params(axis="x", rotation=45)
    ax2 = ax.twinx()
    ax2.plot(namn, kumulativ, color="#DD8452", marker="o")
    ax2.axhline(80, color="grey", linestyle="--", linewidth=1)
    ax2.set_ylim(0, 105)
    ax2.set_ylabel("Kumulativ andel (%)")
    ax.set_title("Pareto-diagram: avvikelser per regel")
    fig.tight_layout()
    fig.savefig(fil, dpi=120)
    print(f"Pareto-diagrammet sparades i {fil}")


if __name__ == "__main__":
    kundfil = sys.argv[1] if len(sys.argv) > 1 else "kunder.csv"
    orderfil = sys.argv[2] if len(sys.argv) > 2 else "ordrar.csv"
    RESULTAT.mkdir(exist_ok=True)
    tabeller = {"kunder": las_csv(kundfil), "ordrar": las_csv(orderfil)}
    rader = mat(tabeller)
    skriv_scorecard(rader, RESULTAT / "scorecard.md")
    rita_pareto(rader, RESULTAT / "pareto.png")
