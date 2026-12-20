"""Skapar labbdata för Trampa AB med inbyggda kvalitetsproblem.

Skriptet använder ett fast frö (seed) så att alla får exakt samma filer.
Kör det från labbens rotkatalog: python verktyg/skapa_data.py
"""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

FRO = 13
DATA = Path(__file__).resolve().parent.parent / "data"

ORTER = {
    "Stockholm": ["111", "112", "113", "114", "115", "116", "117", "118"],
    "Göteborg": ["411", "412", "413", "414", "415", "416", "417", "418"],
    "Malmö": ["211", "212", "213", "214", "215", "216", "217"],
    "Uppsala": ["752", "753", "754"],
    "Linköping": ["581", "582", "583", "584", "585", "586", "587"],
}
ORT_VARIANTER = {
    "Stockholm": ["Sthlm", "STOCKHOLM", "stockholm"],
    "Göteborg": ["Gbg", "GÖTEBORG", "Goteborg"],
    "Malmö": ["Malmo", "MALMÖ"],
    "Uppsala": ["UPPSALA", "Upsala"],
    "Linköping": ["Linkoping", "LKPG"],
}
FORNAMN = ["Anna", "Erik", "Maria", "Johan", "Sara", "Ali", "Fatima", "Lars", "Karin", "Mohammed",
           "Elin", "Oskar", "Sofia", "Ahmed", "Emma", "Nils", "Ida", "Hassan", "Linnea", "Per",
           "Aisha", "Jonas", "Maja", "Leo", "Zeynep", "Kim", "Alex", "Noor", "Viktor", "Agnes"]
EFTERNAMN = ["Andersson", "Johansson", "Karlsson", "Nilsson", "Eriksson", "Larsson", "Olsson",
             "Persson", "Svensson", "Gustafsson", "Lindqvist", "Berg", "Holm", "Al-Rashid", "Yilmaz",
             "Nguyen", "Kowalski", "Hussein", "Lindberg", "Ek", "Sandberg", "Öberg", "Åström", "Haddad"]
DOMANER = ["exempel.se", "post.exempel.com", "mejl.exempel.net"]
ARTIKLAR = [("Stadscykel Trampa City", 6995), ("Elcykel Trampa Volt", 18995), ("Barncykel Trampa Mini", 2495),
            ("Cykelhjälm", 699), ("Cykellås", 449), ("Lampset LED", 299), ("Innerslang", 89),
            ("Cykelservice bas", 595), ("Cykelservice stor", 1295), ("Pakethållare", 399),
            ("Cykelkorg", 349), ("Däck 28 tum", 329)]
BUTIKER = ["Stockholm", "Göteborg", "Malmö", "Uppsala", "Linköping", "Webb"]
BUTIK_FEL = ["Sthlm", "GBG", "Malmo", "webb", "Uppsla"]


def ascii_namn(text):
    return (text.lower().replace("å", "a").replace("ä", "a").replace("ö", "o")
            .replace("é", "e").replace("-", ""))


def skapa_kunder(rnd):
    kunder = []
    for i in range(760):
        kund_id = f"K{10001 + i}"
        fornamn, efternamn = rnd.choice(FORNAMN), rnd.choice(EFTERNAMN)
        ort = rnd.choice(list(ORTER))
        postnummer = f"{rnd.choice(ORTER[ort])} {rnd.randint(10, 99)}"
        fodd = date(1945, 1, 1) + timedelta(days=rnd.randint(0, 22000))
        registrerad = date(2015, 1, 1) + timedelta(days=rnd.randint(0, 4300))
        epost = f"{ascii_namn(fornamn)}.{ascii_namn(efternamn)}{rnd.randint(1, 99)}@{rnd.choice(DOMANER)}"
        telefon = f"070-17406{rnd.randint(0, 99):02d}"
        hemmabutik = ort if rnd.random() < 0.8 else "Webb"
        rad = dict(kund_id=kund_id, fornamn=fornamn, efternamn=efternamn, epost=epost, telefon=telefon,
                   fodelsedatum=fodd.isoformat(), postnummer=postnummer, ort=ort,
                   hemmabutik=hemmabutik, registrerad=registrerad.isoformat())

        r = rnd.random()
        if r < 0.05:
            rad["epost"] = ""
        elif r < 0.075:
            rad["epost"] = rnd.choice([epost.replace("@", ""), epost.rsplit(".", 1)[0], epost.replace("@", " @ "),
                                       rad["telefon"]])
        r = rnd.random()
        if r < 0.02:
            rad["postnummer"] = rnd.choice([postnummer.replace(" ", "")[:4], "XXX XX", postnummer + "0"])
        r = rnd.random()
        if r < 0.05:
            rad["ort"] = rnd.choice(ORT_VARIANTER[ort])
        elif r < 0.065:
            rad["ort"] = rnd.choice([o for o in ORTER if o != ort])
        r = rnd.random()
        if r < 0.025:
            rad["fodelsedatum"] = rnd.choice([fodd.strftime("%d/%m/%Y"), fodd.strftime("%y%m%d")])
        elif r < 0.032:
            rad["fodelsedatum"] = rnd.choice(["1899-01-01", "2031-05-17", "1900-01-01"])
        r = rnd.random()
        if r < 0.03:
            rad["telefon"] = rnd.choice([telefon.replace("-", ""), "+46" + telefon.replace("-", "")[1:], ""])
        kunder.append(rad)

    # Dubbletter: samma person registrerad igen, ofta i webbshopen
    nya = []
    for i, original in enumerate(rnd.sample(kunder, 28)):
        kopia = dict(original)
        kopia["kund_id"] = f"W{5001 + i}"
        kopia["fornamn"] = rnd.choice([original["fornamn"].upper(), original["fornamn"]])
        kopia["epost"] = original["epost"].upper() if rnd.random() < 0.4 else original["epost"]
        kopia["hemmabutik"] = "Webb"
        kopia["registrerad"] = "2025-03-0" + str(rnd.randint(1, 9))
        nya.append(kopia)
    alla = kunder + nya
    rnd.shuffle(alla)
    return alla


def skapa_ordrar(rnd, kunder, start, slut, antal, mysteriet=True, prefix="O", felniva=1.0):
    kund_id = [k["kund_id"] for k in kunder]
    dagar = (slut - start).days
    ordrar = []
    for i in range(antal):
        datum = start + timedelta(days=rnd.randint(0, dagar))
        butik = rnd.choices(BUTIKER, weights=[25, 18, 15, 12, 10, 20])[0]
        artikel, pris = rnd.choice(ARTIKLAR)
        antal_st = 1 if pris > 2000 else rnd.choice([1, 1, 1, 2, 3])
        rad = dict(order_id=f"{prefix}{100001 + i}", datum=datum.isoformat(), butik=butik,
                   kund_id=rnd.choice(kund_id), artikel=artikel, antal=antal_st, styckpris=pris,
                   belopp=antal_st * pris)
        r = rnd.random() / felniva
        if r < 0.012:
            rad["kund_id"] = f"K{rnd.randint(20000, 29999)}"
        elif r < 0.017:
            rad["antal"] = -rad["antal"]
        elif r < 0.024:
            rad["belopp"] = rad["belopp"] + rnd.choice([-100, 100, 1000, -rad["belopp"]])
        elif r < 0.028:
            rad["butik"] = rnd.choice(BUTIK_FEL)
        elif r < 0.031:
            rad["datum"] = rnd.choice(["2062-05-14", "2026-13-02", "2026-02-30"])
        elif r < 0.036:
            rad["kund_id"] = ""
        # Mysteriet: ny kassaversion i Malmö från 7 september fyller i K00000 när fältet lämnas tomt
        if mysteriet and butik == "Malmö" and datum >= date(2026, 9, 7) and rnd.random() < 0.35:
            rad["kund_id"] = "K00000"
        ordrar.append(rad)
    ordrar.sort(key=lambda r: (r["datum"], r["order_id"]))
    return ordrar


def skriv(fil, rader):
    with open(fil, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rader[0]), delimiter=";")
        w.writeheader()
        w.writerows(rader)
    print(f"Skrev {len(rader)} rader till {fil}")


def main():
    rnd = random.Random(FRO)
    DATA.mkdir(exist_ok=True)
    kunder = skapa_kunder(rnd)
    skriv(DATA / "kunder.csv", kunder)
    skriv(DATA / "ordrar.csv", skapa_ordrar(rnd, kunder, date(2026, 1, 5), date(2026, 12, 13), 7200))
    skriv(DATA / "ny_leverans.csv",
          skapa_ordrar(rnd, kunder, date(2026, 12, 14), date(2026, 12, 18), 240, mysteriet=False,
                       prefix="P", felniva=4.0))
    postorter = [dict(postnummerprefix=p, ort=o) for o, lista in ORTER.items() for p in lista]
    skriv(DATA / "postorter.csv", postorter)


if __name__ == "__main__":
    main()
