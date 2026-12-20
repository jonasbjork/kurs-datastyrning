"""Affärsregler för datakvalitet hos Trampa AB.

Varje regel är en funktion som tar emot en tabell (en pandas DataFrame)
och returnerar en serie med True för rader som klarar regeln och False
för rader som bryter mot den.

Reglerna samlas i listan REGLER längst ner. Där anges också vilken
tabell regeln gäller, vilken dimension den mäter och vilket tröskelvärde
(i procent) verksamheten kräver.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import pandas as pd

DATA = Path(__file__).resolve().parent / "data"


def las_csv(namn_eller_sokvag):
    """Läser en CSV-fil som text, så att inget tolkas om automatiskt."""
    sokvag = Path(namn_eller_sokvag)
    if not sokvag.exists():
        sokvag = DATA / namn_eller_sokvag
    return pd.read_csv(sokvag, sep=";", dtype=str, keep_default_na=False)


POSTORTER = las_csv("postorter.csv")
GILTIGA_BUTIKER = {"Stockholm", "Göteborg", "Malmö", "Uppsala", "Linköping", "Webb"}


@dataclass
class Regel:
    namn: str
    tabell: str        # "kunder" eller "ordrar"
    dimension: str
    troskel: float     # lägsta godkända kvalitetsnivå i procent
    kontroll: Callable[[pd.DataFrame], pd.Series]
    beskrivning: str


# Regler för kundtabellen

def epost_finns(df):
    """Exempel: fullständighet - fältet epost får inte vara tomt."""
    return df["epost"].str.strip() != ""


def kund_id_unikt(df):
    """Exempel: unikhet - varje kund_id får bara förekomma en gång."""
    return ~df["kund_id"].duplicated(keep=False)


def epost_format(df):
    """Validitet - e-postadressen ska följa mönstret namn@doman.toppdoman.

    Tomma fält räknas som godkända här, eftersom de redan fångas av epost_finns.
    """
    tom = df["epost"].str.strip() == ""
    giltig = df["epost"].str.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    return tom | giltig


def epost_unik(df):
    """Unikhet - samma e-postadress (oavsett versaler) får bara finnas en gång.

    UPPGIFT 2a: gör om adresserna till gemener med .str.strip().str.lower() och använd
    .duplicated(keep=False). Tomma adresser ska räknas som godkända här.
    """
    return None


def postnummer_format(df):
    r"""Validitet - postnumret ska ha formatet 123 45.

    UPPGIFT 2b: titta på epost_format. Mönstret \d betyder en siffra och \d{3}
    betyder exakt tre siffror.
    """
    return None


def fodelsedatum_giltigt(df):
    """Validitet - datumet ska ha formatet ÅÅÅÅ-MM-DD och ligga mellan 1910 och 2012.

    UPPGIFT 2c: pd.to_datetime(..., format="%Y-%m-%d", errors="coerce") gör om
    texten till datum och ger NaT för allt som inte följer formatet. Använd
    sedan .between("1910-01-01", "2012-12-31").
    """
    return None


def ort_matchar_postnummer(df):
    """Konsistens - orten ska stämma med postnumrets tre första siffror.

    UPPGIFT 2d: skapa en uppslagstabell med dict(zip(POSTORTER["postnummerprefix"],
    POSTORTER["ort"])). Ta ut de tre första tecknen i postnumret med .str[:3]
    och slå upp den förväntade orten med .map(). Jämför sedan med kolumnen ort.
    """
    return None


# Regler för ordertabellen

def order_kund_finns(df):
    """Integritet - varje order ska höra till en kund som finns i kundregistret."""
    kunder = las_csv("kunder.csv")
    return df["kund_id"].isin(kunder["kund_id"])


def antal_positivt(df):
    """Intervall - antal ska vara ett heltal större än noll.

    UPPGIFT 2e: pd.to_numeric(df["antal"], errors="coerce") gör om text till tal.
    """
    return None


def belopp_stammer(df):
    """Korrekthet - belopp ska vara antal gånger styckpris.

    UPPGIFT 2f: gör om antal, styckpris och belopp till tal på samma sätt som i
    antal_positivt och jämför belopp med antal * styckpris.
    """
    return None


def butik_i_doman(df):
    """Värdedomän - butiken ska vara en av Trampas sex försäljningskanaler."""
    return df["butik"].isin(GILTIGA_BUTIKER)


def orderdatum_giltigt(df):
    """Validitet och aktualitet - datumet ska vara ett riktigt datum som inte ligger i framtiden.

    UPPGIFT 2g: samma teknik som i fodelsedatum_giltigt. Godkänn datum från och med
    2015-01-01 till och med 2026-12-31.
    """
    return None


REGLER = [
    Regel("epost_finns", "kunder", "Fullständighet", 98.0, epost_finns,
          "Alla kunder ska ha en e-postadress"),
    Regel("kund_id_unikt", "kunder", "Unikhet", 100.0, kund_id_unikt,
          "Varje kund_id förekommer en gång"),
    Regel("epost_format", "kunder", "Validitet", 99.0, epost_format,
          "E-postadressen har giltigt format"),
    Regel("epost_unik", "kunder", "Unikhet", 99.5, epost_unik,
          "Samma e-postadress finns bara på en kund"),
    Regel("postnummer_format", "kunder", "Validitet", 99.0, postnummer_format,
          "Postnumret har formatet 123 45"),
    Regel("fodelsedatum_giltigt", "kunder", "Validitet", 99.0, fodelsedatum_giltigt,
          "Födelsedatum är ÅÅÅÅ-MM-DD och rimligt"),
    Regel("ort_matchar_postnummer", "kunder", "Konsistens", 98.0, ort_matchar_postnummer,
          "Orten stämmer med postnumret"),
    Regel("order_kund_finns", "ordrar", "Integritet", 99.0, order_kund_finns,
          "Ordern hör till en befintlig kund"),
    Regel("antal_positivt", "ordrar", "Validitet", 99.5, antal_positivt,
          "Antal är större än noll"),
    Regel("belopp_stammer", "ordrar", "Korrekthet", 99.5, belopp_stammer,
          "Belopp = antal x styckpris"),
    Regel("butik_i_doman", "ordrar", "Validitet", 99.5, butik_i_doman,
          "Butiken finns i listan över butiker"),
    Regel("orderdatum_giltigt", "ordrar", "Validitet", 99.5, orderdatum_giltigt,
          "Orderdatum är ett giltigt datum, inte i framtiden"),
]
