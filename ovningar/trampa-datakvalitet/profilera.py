"""Steg 1: Profilera en tabell.

Skriptet tar fram enkel statistik för varje kolumn: antal tomma värden,
antal unika värden, kortaste och längsta värde, de vanligaste värdena och
vilka teckenmönster som förekommer. Det är samma typ av statistik som ett
profileringsverktyg tar fram (DMBOK avsnitt 1.3.9).

Användning: python profilera.py kunder.csv
"""

import re
import sys

from regler import las_csv


def monster(varde):
    """Gör om ett värde till ett mönster: siffror blir 9, bokstäver blir A."""
    varde = re.sub(r"\d", "9", varde)
    return re.sub(r"[^\W\d_]", "A", varde)


def profilera(df):
    print(f"Antal rader: {len(df)}  Antal kolumner: {len(df.columns)}\n")
    for kolumn in df.columns:
        varden = df[kolumn]
        icke_tomma = varden[varden.str.strip() != ""]
        langder = icke_tomma.str.len()
        print(f"== {kolumn} ==")
        print(f"  tomma värden:   {len(varden) - len(icke_tomma)}")
        print(f"  unika värden:   {varden.nunique()}")
        if len(icke_tomma):
            print(f"  längd min/max:  {langder.min()} / {langder.max()}")
            print(f"  minsta värde:   {icke_tomma.min()}")
            print(f"  största värde:  {icke_tomma.max()}")
        print("  vanligaste värden:")
        for varde, antal in varden.value_counts().head(5).items():
            print(f"    {antal:6d}  {varde!r}")
        print("  vanligaste mönster:")
        for varde, antal in icke_tomma.map(monster).value_counts().head(5).items():
            print(f"    {antal:6d}  {varde}")
        print()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Användning: python profilera.py <fil.csv>")
    profilera(las_csv(sys.argv[1]))
