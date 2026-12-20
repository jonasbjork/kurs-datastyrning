"""Steg 7: En enkel databrandvägg (data firewall).

Skriptet kontrollerar en ny leverans av ordrar mot alla orderregler innan
den släpps in i Trampas system. Om någon regel hamnar under sitt
tröskelvärde stoppas leveransen och skriptet avslutas med returkod 1.
Annars avslutas det med returkod 0.

Användning: python brandvagg.py data/ny_leverans.csv
"""

import sys

from regler import REGLER, las_csv


def kontrollera(fil):
    ordrar = las_csv(fil)
    godkand = True
    print(f"Kontrollerar {fil} ({len(ordrar)} rader)\n")
    for regel in [r for r in REGLER if r.tabell == "ordrar"]:
        resultat = regel.kontroll(ordrar)
        if resultat is None:
            print(f"  {regel.namn:22s} HOPPAS ÖVER (regeln är inte skriven än)")
            continue
        avvikelser = int((~resultat.fillna(False).astype(bool)).sum())
        niva = 100 * (len(ordrar) - avvikelser) / len(ordrar)
        status = "OK" if niva >= regel.troskel else "STOPP"
        godkand = godkand and status == "OK"
        print(f"  {regel.namn:22s} {niva:6.1f} %  (tröskel {regel.troskel:.1f} %)  {status}")
    return godkand


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Användning: python brandvagg.py <fil.csv>")
    if kontrollera(sys.argv[1]):
        print("\nLeveransen är godkänd och kan läsas in.")
        sys.exit(0)
    print("\nLeveransen är STOPPAD. Skicka tillbaka den till leverantören med rapporten ovan.")
    sys.exit(1)
