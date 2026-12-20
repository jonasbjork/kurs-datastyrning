# Laboration: Datakvalitetsdetektiven på Trampa AB

I den här laborationen granskas Trampa AB:s kund- och orderdata med Python. Arbetet följer samma väg som kapitel 13 i DAMA-DMBOK och videon "5. Data Quality": först profileras datan, sedan skrivs affärsregler, kvaliteten mäts och följs upp över tid, en rotorsak spåras och till sist rättas datan och skyddas med en databrandvägg.

Mitt i allt finns också ett mysterium att lösa.

Efter laborationen ska du kunna:

- profilera en tabell och tolka resultatet
- formulera affärsregler för datakvalitet och koppla dem till dimensioner
- räkna ut kvalitetsnivåer och sammanställa dem i ett *scorecard*
- använda Pareto-analys och kontrolldiagram (*statistical process control*, SPC) för att hitta var problemen finns
- genomföra en enkel rotorsaksanalys
- skilja mellan automatisk och manuellt styrd rättning av data
- förklara vad en databrandvägg (*data firewall*) gör

> **Tidsåtgång:** cirka tre till fyra timmar. Uppgift 1-4 går bra att göra under ett pass och uppgift 5-7 under nästa.

## Bakgrund

Trampa AB är cykelkedjan som förekom i [fallbeskrivningen tidigare](../trampa-ab/): fem butiker, en webbshop och ett antal system som vuxit fram utan någon som haft ansvar för helheten. Efter förra omgången har ledningen startat ett program för datakvalitet och du är ny i datakvalitetsteamet.

Den första uppgiften kommer från marknadschefen:

> "Vi ska skicka ett utskick till kundklubben inför vårsäsongen, men jag litar inte på kundregistret. Dessutom säger butikschefen i Malmö att deras försäljningsrapport per kund har sett konstig ut sedan i höstas. Kan ni ta reda på hur illa det är och varför?"

Teamet har fått exporter från kundregistret och ordersystemet för 2026, en referenstabell över postnummer och ett utdrag ur IT-avdelningens händelselogg.

> All data i laborationen är påhittad. Telefonnumren kommer från den serie som Post- och telestyrelsen har reserverat för att användas som exempel och e-postadresserna använder påhittade domäner.

## Filerna i laborationen

| Fil | Innehåll |
|---|---|
| `data/kunder.csv` | Kundregistret, 788 rader |
| `data/ordrar.csv` | Alla ordrar under 2026, 7 200 rader |
| `data/postorter.csv` | Referenstabell: vilka postnummer som hör till vilken ort |
| `data/ny_leverans.csv` | En ny leverans av ordrar från en extern partner |
| `data/handelselogg.txt` | Utdrag ur IT-avdelningens händelselogg |
| `regler.py` | Affärsreglerna, det är här största delen av programmeringen sker |
| `profilera.py` | Profilerar en tabell |
| `scorecard.py` | Mäter alla regler och skapar scorecard och Pareto-diagram |
| `kontrolldiagram.py` | Ritar kontrolldiagram per butik och vecka |
| `ratta.py` | Rättar kunddata och loggar varje ändring |
| `brandvagg.py` | Kontrollerar en ny leverans innan den släpps in |
| `requirements.txt` | Pythonpaketen som laborationen behöver |
| `verktyg/skapa_data.py` | Skriptet som skapade datan, om den behöver återskapas |

Alla resultat hamnar i katalogen `resultat/`, som skapas automatiskt första gången ett skript körs.

## Förberedelser

Laborationen kräver Python 3 och två paket: *pandas* för att arbeta med tabeller och *matplotlib* för att rita diagram. Paketen installeras i en virtuell miljö (*virtual environment*), det vill säga en egen katalog med Python och paket som bara gäller för den här laborationen. Då påverkas inget annat på datorn.

Kontrollera först att Python 3 finns installerat:

```console
python3 --version
```

Om kommandot inte hittas, installera senaste Python 3 från <https://www.python.org/downloads/>. I Linux och macOS finns det ofta redan installerat. På Windows heter kommandot oftast `python` i stället för `python3`.

> [!TIP]
> Installera Python i Windows genom att öppna en terminal och skriv:
>
> ```console
> winget install -e --id Python.Python.3.12
> ```
>
> Starta sedan en ny terminal så att Windows hittar Python.

Öppna en terminal i laborationens katalog och skapa den virtuella miljön:

```console
python3 -m venv .venv
```

`-m venv`
: kör Pythons inbyggda modul `venv`, som skapar virtuella miljöer.

`.venv`
: namnet på katalogen där miljön hamnar. Punkten i början gör katalogen dold på macOS och Linux.

Aktivera sedan miljön. På macOS och Linux:

```console
source .venv/bin/activate
```

På Windows i PowerShell:

```console
.venv\Scripts\Activate.ps1
```

När miljön är aktiv visas `(.venv)` först i terminalens prompt. Från och med nu räcker det att skriva `python`, oavsett operativsystem.

Installera paketen:

```console
pip install -r requirements.txt
```

`pip`
: Pythons pakethanterare.

`install -r requirements.txt`
: installerar alla paket som står listade i filen `requirements.txt`.

> [!IMPORTANT]
> **Kom ihåg:** den virtuella miljön behöver aktiveras på nytt varje gång en ny terminal öppnas. Om ett skript klagar på att `pandas` saknas är det nästan alltid det som har glömts bort.

## Uppgift 1 - Profilera datan

Innan några regler skrivs behöver teamet förstå hur datan ser ut. Det är precis vad *data profiling* går ut på (DMBOK avsnitt 1.3.9).

> [!TIP]
> `.csv`-filerna ligger i katalogen `data/`

Kör profileringen av kundregistret:

```console
python profilera.py kunder.csv
```

För varje kolumn visar skriptet antalet tomma värden, antalet unika värden, kortaste och längsta värde, minsta och största värde, de fem vanligaste värdena och de fem vanligaste *mönstren*. I ett mönster har varje siffra bytts mot `9` och varje bokstav mot `A`, så att postnumret `111 55` blir `999 99`. Mönster är ett snabbt sätt att upptäcka värden som har fel format.

Resultatet blir långt. Spara det gärna i en fil för att lättare kunna läsa det:

```console
python profilera.py kunder.csv > resultat_profilering.txt
```

`>`
: skickar utdata till en fil i stället för till skärmen.

Besvara frågorna:

1. Hur många kunder saknar e-postadress?
2. Vilka olika mönster finns i kolumnen `postnummer`? Vilka av dem är fel?
3. Vilka mönster finns i `fodelsedatum`? Vilka olika datumformat verkar ha använts?
4. Vad är det minsta och största födelsedatumet? Är båda rimliga?
5. Titta på kolumnen `ort`. Hur många unika värden finns? Hur många orter har Trampa egentligen kunder i? Vad beror skillnaden på?
6. Profilera även `ordrar.csv`. Hittar du något i kolumnerna `butik`, `antal` eller `datum` som ser misstänkt ut?
7. Profileringen hittar många problem, men inte alla. Ge exempel på ett problem som profileringen *inte* kan upptäcka på egen hand. Vem behöver tolka resultatet?

## Uppgift 2 - Skriv affärsreglerna

Öppna `regler.py` i en editor, till exempel Visual Studio Code. Filen innehåller affärsregler för datakvalitet (DMBOK avsnitt 1.3.7). Varje regel är en Pythonfunktion som får en tabell och returnerar en serie med `True` för rader som klarar regeln och `False` för rader som bryter mot den.

Fem regler är redan färdiga och fungerar som exempel:

`epost_finns`
: fullständighet, fältet får inte vara tomt.

`kund_id_unikt`
: unikhet, ingen kund får ha samma id som en annan.

`epost_format`
: validitet, adressen kontrolleras mot ett reguljärt uttryck (*regular expression*).

`order_kund_finns`
: integritet, varje order måste höra till en kund som finns i kundregistret.

`butik_i_doman`
: värdedomän, butiken måste finnas i listan över giltiga butiker.

Sju regler är markerade med `UPPGIFT 2a` till `UPPGIFT 2g` och returnerar just nu `None`. Skriv klart dem en i taget med hjälp av tipsen i varje funktion. Längst ner i filen finns listan `REGLER`, där varje regel kopplas till en dimension och ett tröskelvärde. Den listan behöver inte ändras.

Testa efter varje regel genom att köra:

```console
python scorecard.py
```

Regler som inte är skrivna än hoppas över, så det går bra att köra skriptet när som helst.

> [!TIP]
> Det går att prova en regel direkt i Pythons interaktiva läge. Starta `python`, skriv `from regler import *` och sedan till exempel `kunder = las_csv("kunder.csv")` följt av `postnummer_format(kunder).value_counts()`. Då syns hur många rader som klarar regeln.

Besvara frågorna:

1. Vilken dimension mäter respektive regel? Jämför med de sex kärndimensionerna från DAMA UK.
2. Regeln `epost_format` godkänner tomma fält. Varför är det rimligt att två olika regler mäter tomma fält respektive felaktigt format?
3. Vad är skillnaden mellan `fodelsedatum_giltigt` och en regel som skulle mäta korrekthet (*accuracy*) för födelsedatum? Vad skulle krävas för att mäta korrekthet?
4. Tröskelvärdet för `epost_finns` är 98 %. Vem i organisationen bör bestämma ett sådant värde och varför?

## Uppgift 3 - Mät kvaliteten och läs scorecardet

När alla regler är skrivna, kör:

```console
python scorecard.py
```

Skriptet räknar ut kvalitetsnivån för varje regel med formeln från kapitlet och videon:

```text
giltig nivå = (antal tester - antal avvikelser) / antal tester
```

Resultatet sparas som en Markdowntabell i `resultat/scorecard.md`.

Besvara frågorna:

1. Hur många regler klarar sitt tröskelvärde?
2. Välj en regel och räkna ut kvalitetsnivån för hand. Stämmer det med skriptets resultat?
3. Vilken regel har lägst nivå för kundtabellen? Vad skulle det innebära för marknadschefens utskick?
4. Vem i organisationen skulle ha nytta av att se scorecardet? Behöver alla se samma detaljnivå?

## Uppgift 4 - Pareto-analys

Skriptet i förra uppgiften ritade också ett Pareto-diagram, `resultat/pareto.png`. Staplarna visar antalet avvikelser per regel, sorterade från flest till färst. Linjen visar den kumulativa andelen och den streckade linjen markerar 80 %.

Pareto-principen, eller 80/20-regeln, säger att en stor del av problemen ofta kommer från ett fåtal orsaker.

Besvara frågorna:

1. Vilken regel står för flest avvikelser?
2. Hur många regler behövs för att täcka 80 % av alla avvikelser?
3. Om teamet bara har tid att arbeta med en regel den här månaden, vilken bör det vara? Räcker antalet avvikelser som grund för det beslutet, eller behövs mer information? Tänk på vad kapitlet säger om kritisk data och affärspåverkan.

## Uppgift 5 - Detektivarbetet

Nu är det dags för butikschefens fråga: varför ser Malmös försäljning per kund konstig ut sedan i höstas?

Kör kontrolldiagrammet för regeln `order_kund_finns`:

```console
python kontrolldiagram.py order_kund_finns
```

Skriptet räknar ut andelen ordrar med avvikelse per vecka och butik. De första 20 veckorna används som baslinje. Den gröna linjen är medelvärdet och de röda streckade linjerna är kontrollgränserna, tre standardavvikelser från medelvärdet. Veckor utanför gränserna markeras med röda punkter och skrivs ut i terminalen. Diagrammet sparas i `resultat/`.

Titta sedan närmare på Malmös ordrar. Kör följande kommando, som visar de vanligaste kund-id:na i Malmö:

```console
python -c "from regler import las_csv; o = las_csv('ordrar.csv'); print(o[o.butik == 'Malmö'].kund_id.value_counts().head())"
```

`-c`
: gör det möjligt att skicka en kort bit Pythonkod direkt på kommandoraden i stället för att skriva en fil.

`o[o.butik == 'Malmö']`
: filtrerar fram de ordrar där butiken är Malmö.

`.kund_id.value_counts().head()`
: räknar hur många gånger varje kund-id förekommer och visar de fem vanligaste.

Läs till sist `data/handelselogg.txt`.

Besvara frågorna:

1. Vilken butik avviker och från vilken vecka?
2. Vilket kund-id dominerar i Malmö? Finns den kunden i kundregistret?
3. Vilken händelse i händelseloggen kan förklara mönstret?
4. Gör en rotorsaksanalys med tekniken *fem varför*. Börja med "Varför ser Malmös försäljning per kund konstig ut?" och fråga varför tills du når en orsak som, om den tas bort, gör att problemet försvinner.
5. Vilken av kapitlets fem orsaksgrupper (ledarskap, inmatningsprocesser, databehandling, systemdesign eller rättning av problem) hör rotorsaken till? Kan den höra till fler än en?
6. Kontrolldiagrammet för Stockholm har en röd punkt, vecka 36. Är det också ett tecken på ett verkligt problem eller kan det vara slumpen? Hur skulle teamet kunna ta reda på det?
7. Kör kontrolldiagrammet för `belopp_stammer`. Varför ger det fler röda punkter som troligen *inte* betyder något? Tips: hur många avvikelser per vecka handlar det om och hur påverkar det standardavvikelsen i baslinjen?
8. Föreslå åtgärder för Malmöproblemet: både en kortsiktig och en som tar bort rotorsaken. Vilka personer eller roller behöver vara med?

## Uppgift 6 - Rätta datan

Kör rättningsskriptet:

```console
python ratta.py
```

Skriptet gör två saker, som motsvarar två av de tre sätten att rätta data i DMBOK avsnitt 4.2:

Automatisk rättning
: e-postadresser görs om till gemener, datum och telefonnummer standardiseras och orten hämtas från postnumret. Ändringarna sparas direkt.

Manuellt styrd rättning
: kunder som delar e-postadress listas i `resultat/dubblettkandidater.csv`. De slås inte ihop automatiskt, eftersom en människa behöver granska dem först.

Varje ändring skrivs till `resultat/andringslogg.csv` med gammalt värde, nytt värde, metod och tidpunkt. Originalfilen `data/kunder.csv` lämnas orörd och den rättade versionen sparas i `resultat/kunder_rattad.csv`.

Mät nu kvaliteten på den rättade filen:

```console
python scorecard.py resultat/kunder_rattad.csv
```

Besvara frågorna:

1. Vilka regler förbättrades och vilka förbättrades inte? Varför?
2. Öppna `andringslogg.csv`. Varför är det viktigt att logga varje ändring?
3. Den automatiska rättningen antar att postnumret är rätt och att orten är fel. Hitta ett exempel i ändringsloggen där det antagandet kanske inte stämmer. Vilken risk innebär automatisk rättning?
4. Öppna `dubblettkandidater.csv` och granska ett par av kandidaterna. Är det samma person? Vilken post bör behållas och vilken information behöver i så fall flyttas över?
5. Rättningen löser symptomen i kundregistret. Vad behöver göras för att samma fel inte ska uppstå igen? Tänk på principen *prevention*.

## Uppgift 7 - Databrandväggen

En extern partner har skickat en ny leverans med ordrar, `data/ny_leverans.csv`. Innan den släpps in i Trampas system ska den kontrolleras mot alla orderregler. Det är precis vad en databrandvägg gör (DMBOK avsnitt 4.1).

```console
python brandvagg.py data/ny_leverans.csv
```

Skriptet skriver ut kvalitetsnivån för varje regel och jämför den med tröskelvärdet. Om någon regel hamnar under sitt tröskelvärde avslutas skriptet med returkod `1`, annars med `0`. Returkoden gör det möjligt för andra program att reagera automatiskt.

Visa returkoden direkt efter körningen. På macOS och Linux:

```console
echo $?
```

`$?`
: innehåller returkoden från det senast körda kommandot.

På Windows i PowerShell:

```console
echo $LASTEXITCODE
```

Returkoden kan användas för att bara läsa in leveransen om den är godkänd. På macOS och Linux:

```console
python brandvagg.py data/ny_leverans.csv && echo "Läser in leveransen..."
```

`&&`
: kör nästa kommando bara om det föregående lyckades, det vill säga gav returkod `0`.

Besvara frågorna:

1. Godkändes leveransen? Vilka regler stoppade den?
2. Kapitlet tar upp att organisationen ska ställa krav på kvalitet hos externa dataleverantörer. Skriv ett kort mejl till leverantören som förklarar varför leveransen stoppades. Använd siffrorna från rapporten.
3. Vilka delar av en SLA för datakvalitet (DMBOK avsnitt 2.7.4) skulle vara bra att ha avtalat med leverantören innan leveransen kom?
4. Är det alltid rätt att stoppa en hel leverans om en enda regel ligger under tröskelvärdet? Vilka alternativ finns?

## Extrauppgifter

För den som vill fördjupa sig:

- Skriv en ny regel, `telefon_format`, som kontrollerar att telefonnumret har formatet `070-1234567`. Lägg till den i listan `REGLER` och välj dimension och tröskelvärde.
- Ändra `kontrolldiagram.py` så att baslinjen räknas på hela årets veckor i stället för de första 20. Hur påverkar det Malmös diagram? Varför är det en dålig idé att låta perioden med problemet ingå i baslinjen?
- Kör `python verktyg/skapa_data.py` med ett annat värde på `FRO` i skriptet. Ger reglerna liknande resultat? Vad säger det om hur robusta reglerna är?

## Dokumentera

Dokumentera för din egen skull:

- filen `regler.py` med alla sju regler färdiga
- filen `resultat/scorecard.md` från uppgift 3
- svaren på frågorna i uppgift 1-7, gärna i en Markdownfil
- rotorsaksanalysen från uppgift 5 och mejlet från uppgift 7

## Koppling till kapitel 13 och videon

| Moment i laborationen | Avsnitt i DMBOK kapitel 13 |
|---|---|
| Profilering | 1.3.9 Data Profiling, 3.1 Data Profiling Tools |
| Affärsregler och dimensioner | 1.3.3 Data Quality Dimensions, 1.3.7 Data Quality Business Rule Types |
| Scorecard och tröskelvärden | 2.7.2 Measure and Monitor Data Quality, 2.7.5 Develop Data Quality Reporting |
| Pareto-analys och fem varför | 4.6 Root Cause Analysis |
| Kontrolldiagram | 4.5 Statistical Process Control |
| Rättning och ändringslogg | 1.3.10 Data Quality and Data Processing, 4.2 Corrective Actions |
| Databrandvägg och leverantörskrav | 4.1 Preventive Actions, 2.7.4 Data Quality SLA |
