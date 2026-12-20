"""Steg 6: Rätta kunddata.

Skriptet visar två av de tre sätten att rätta data som DMBOK beskriver:

- Automatisk rättning: regelbaserad standardisering som sparas direkt.
- Manuellt styrd rättning: skriptet föreslår, en människa granskar.

Varje ändring loggas i en ändringslogg, så att det alltid går att se vad
som ändrades, varför och hur. Originalfilen lämnas orörd.

Användning: python ratta.py
"""

from datetime import datetime
from pathlib import Path

import pandas as pd

from regler import POSTORTER, las_csv

RESULTAT = Path(__file__).resolve().parent / "resultat"


class Andringslogg:
    def __init__(self):
        self.rader = []

    def andra(self, df, index, kolumn, nytt, metod):
        gammalt = df.at[index, kolumn]
        if gammalt != nytt:
            self.rader.append(dict(kund_id=df.at[index, "kund_id"], kolumn=kolumn, gammalt=gammalt,
                                   nytt=nytt, metod=metod, tidpunkt=datetime.now().isoformat(timespec="seconds")))
            df.at[index, kolumn] = nytt


def standardisera_epost(varde):
    return varde.strip().lower()


def standardisera_datum(varde):
    """Gör om 12/03/1985 och 850312 till 1985-03-12. Övriga värden lämnas orörda."""
    for format_ in ("%d/%m/%Y", "%y%m%d"):
        try:
            datum = datetime.strptime(varde, format_)
        except ValueError:
            continue
        if datum.year > 2012:          # 850312 tolkas annars som 2085
            datum = datum.replace(year=datum.year - 100)
        return datum.strftime("%Y-%m-%d")
    return varde


def standardisera_telefon(varde):
    """Gör om 0701740612 och +46701740612 till 070-1740612."""
    siffror = "".join(t for t in varde if t.isdigit())
    if siffror.startswith("46"):
        siffror = "0" + siffror[2:]
    if len(siffror) == 10 and siffror.startswith("07"):
        return f"{siffror[:3]}-{siffror[3:]}"
    return varde


def ratta_automatiskt(df, logg):
    karta = dict(zip(POSTORTER["postnummerprefix"], POSTORTER["ort"]))
    for i in df.index:
        logg.andra(df, i, "epost", standardisera_epost(df.at[i, "epost"]), "automatisk: gemener")
        logg.andra(df, i, "fodelsedatum", standardisera_datum(df.at[i, "fodelsedatum"]), "automatisk: datumformat")
        logg.andra(df, i, "telefon", standardisera_telefon(df.at[i, "telefon"]), "automatisk: telefonformat")
        ort = karta.get(df.at[i, "postnummer"][:3])
        if ort:
            logg.andra(df, i, "ort", ort, "automatisk: ort från postnummer")


def foresla_dubbletter(df):
    """Manuellt styrd rättning: lista kunder som delar e-postadress."""
    har_epost = df[df["epost"] != ""]
    dubbletter = har_epost[har_epost["epost"].duplicated(keep=False)]
    return dubbletter.sort_values(["epost", "registrerad"])


if __name__ == "__main__":
    RESULTAT.mkdir(exist_ok=True)
    kunder = las_csv("kunder.csv")
    logg = Andringslogg()
    ratta_automatiskt(kunder, logg)

    kunder.to_csv(RESULTAT / "kunder_rattad.csv", sep=";", index=False)
    pd.DataFrame(logg.rader).to_csv(RESULTAT / "andringslogg.csv", sep=";", index=False)
    dubbletter = foresla_dubbletter(kunder)
    dubbletter.to_csv(RESULTAT / "dubblettkandidater.csv", sep=";", index=False)

    print(f"Automatiska ändringar: {len(logg.rader)} (se resultat/andringslogg.csv)")
    print(pd.DataFrame(logg.rader)["metod"].value_counts().to_string())
    print(f"\nDubblettkandidater att granska manuellt: {len(dubbletter)} rader "
          f"(se resultat/dubblettkandidater.csv)")
    print("Rättad kundfil: resultat/kunder_rattad.csv")
