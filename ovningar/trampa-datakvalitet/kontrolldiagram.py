"""Steg 5: Följ en regel över tid med ett kontrolldiagram (SPC).

Skriptet räknar ut andelen avvikelser per vecka och butik för en regel.
De första 20 veckorna används som baslinje: mittlinjen är medelvärdet
och kontrollgränserna ligger tre standardavvikelser från medelvärdet.
Veckor utanför gränserna skrivs ut i terminalen.

Användning: python kontrolldiagram.py [regelnamn]
"""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from regler import REGLER, las_csv

RESULTAT = Path(__file__).resolve().parent / "resultat"
BASLINJE_VECKOR = 20


def veckoandel(ordrar, regel):
    df = ordrar.copy()
    df["avvikelse"] = ~regel.kontroll(df).fillna(False).astype(bool)
    df["datum"] = pd.to_datetime(df["datum"], format="%Y-%m-%d", errors="coerce")
    df = df.dropna(subset=["datum"])
    df["vecka"] = df["datum"].dt.isocalendar().week
    return df.groupby(["butik", "vecka"])["avvikelse"].mean().mul(100).unstack(level=0)


def rita(andelar, regelnamn, fil):
    butiker = ["Stockholm", "Göteborg", "Malmö", "Uppsala", "Linköping", "Webb"]
    fig, axlar = plt.subplots(3, 2, figsize=(12, 9), sharex=True)
    for ax, butik in zip(axlar.flat, butiker):
        serie = andelar[butik].dropna()
        bas = serie.iloc[:BASLINJE_VECKOR]
        medel, std = bas.mean(), bas.std()
        ovre, undre = medel + 3 * std, max(medel - 3 * std, 0)
        ax.plot(serie.index, serie.values, marker=".", color="#4C72B0")
        ax.axhline(medel, color="green", linewidth=1, label="medel")
        ax.axhline(ovre, color="red", linestyle="--", linewidth=1, label="kontrollgräns")
        ax.axhline(undre, color="red", linestyle="--", linewidth=1)
        utanfor = serie[(serie > ovre) | (serie < undre)]
        ax.scatter(utanfor.index, utanfor.values, color="red", zorder=3)
        ax.set_title(butik)
        ax.set_ylabel("% avvikelser")
        if len(utanfor):
            ord_ = "vecka" if len(utanfor) == 1 else "veckor"
            print(f"{butik}: {len(utanfor)} {ord_} utanför gränserna: {', '.join(map(str, utanfor.index))}")
    axlar[0, 0].legend(loc="upper left")
    for ax in axlar[-1]:
        ax.set_xlabel("Vecka")
    fig.suptitle(f"Kontrolldiagram per butik: {regelnamn}")
    fig.tight_layout()
    fig.savefig(fil, dpi=120)
    print(f"Kontrolldiagrammet sparades i {fil}")


if __name__ == "__main__":
    regelnamn = sys.argv[1] if len(sys.argv) > 1 else "order_kund_finns"
    regel = next((r for r in REGLER if r.namn == regelnamn and r.tabell == "ordrar"), None)
    if regel is None:
        sys.exit(f"Hittar ingen orderregel som heter {regelnamn}")
    RESULTAT.mkdir(exist_ok=True)
    andelar = veckoandel(las_csv("ordrar.csv"), regel)
    rita(andelar, regelnamn, RESULTAT / f"kontrolldiagram_{regelnamn}.png")
