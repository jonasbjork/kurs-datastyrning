# Instuderingsfrågor: Datakvalitet (kapitel 13)

> [!NOTE]
> Dessa frågor är framtagna med hjälp av [Claude by Antrophic](https://claude.ai).

De här frågorna är ett stöd för att bearbeta kapitel 13, *Data Quality*, i DAMA-DMBOK och videoföreläsningen "5. Data Quality" i kursserien *Data Governance - A Complete Course*. Frågorna följer ungefär samma ordning som kapitlet och videon, så det går bra att arbeta med dem avsnitt för avsnitt under läsningen eller medan videon spelas.

Frågorna är av tre slag:

- **Förstå** - förklara ett begrepp eller en modell med egna ord.
- **Tillämpa** - använd kunskapen på ett exempel eller en beräkning.
- **Reflektera** - resonera kring hur det fungerar i en verklig organisation, gärna en du själv känner till.

> [!TIP]
> Försök formulera svaren med egna ord istället för att översätta boken mening för mening. Den som kan förklara ett begrepp för en kurskamrat utan att titta i boken har förstått det.

## Källor

- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan, kapitel 13 "Data Quality".
- EducationTopicsExplained, "5. Data Quality", del av spellistan *Data Governance - A Complete Course*: <https://www.youtube.com/watch?v=P6cP4pqSOnI>

## Del 1 - Varför datakvalitet spelar roll

1. **Förstå:** Både boken och videon börjar med ett antagande som många organisationer gör om sin data. Vilket är antagandet och varför stämmer det inte alltid?
2. **Förstå:** Nämn minst tre faktorer som enligt kapitlet kan leda till dålig datakvalitet i en organisation.
3. **Förstå:** Ge fyra exempel på direkta kostnader som dålig datakvalitet kan orsaka.
4. **Förstå:** Vilka fyra affärsmässiga drivkrafter (*business drivers*) finns det för att starta ett program för datakvalitet?
5. **Reflektera:** Boken skriver att högkvalitativ data "inte är ett mål i sig". Vad menar författarna med det och vad är data av hög kvalitet i stället ett medel för?

## Del 2 - Mål och principer

6. **Förstå:** Beskriv de fyra övergripande målen för ett program för datakvalitet.
7. **Förstå:** Förklara med egna ord vad principen *prevention* innebär och varför den anses viktigare än att rätta enskilda poster.
8. **Förstå:** Vad är skillnaden mellan att åtgärda ett *symptom* och att åtgärda en *rotorsak* (*root cause remediation*)? Ge ett eget exempel.
9. **Förstå:** Principen *criticality* säger att arbetet ska fokusera på den mest kritiska datan. Vilka faktorer kan avgöra om data räknas som kritisk? Varför räknas masterdata alltid som kritisk?
10. **Reflektera:** Principen *connected to service levels* kopplar datakvalitet till SLA (*Service Level Agreement*). Varför kan det vara en fördel att skriva in datakvalitet i ett avtal i stället för att bara ha det som en intern ambition?

## Del 3 - Vad är datakvalitet?

11. **Förstå:** Boken påpekar att termen *data quality* används på två olika sätt. Vilka är de två betydelserna?
12. **Förstå:** Enligt DMBOK är data av hög kvalitet "i den grad den möter datakonsumenternas förväntningar och behov". Vad innebär det att datakvalitet därmed är *kontextberoende*?
13. **Reflektera:** Samma datamängd kan vara av hög kvalitet för en avdelning och av låg kvalitet för en annan. Hitta på ett exempel som visar detta.
14. **Förstå:** Varför är det viktigt med en löpande dialog mellan datakonsumenterna och de som förvaltar datan?

## Del 4 - Dimensioner av datakvalitet

15. **Förstå:** Vad är en *datakvalitetsdimension*? Varför används ordet dimension (tänk på längd, bredd och höjd)?
16. **Förstå:** DAMA UK beskrev 2013 sex kärndimensioner. Nämn alla sex och förklara var och en med en mening.
17. **Tillämpa:** Vilken av de sex kärndimensionerna bryts i följande fall?
    - a) Samma kund finns registrerad tre gånger i kundregistret.
    - b) Ett postnummer innehåller bokstäver.
    - c) En kund har flyttat för två år sedan men adressen är inte uppdaterad.
    - d) Fältet för e-postadress är tomt för 40 % av kunderna.
    - e) Kundens födelsedatum skiljer sig mellan CRM-systemet och faktureringssystemet.
    - f) Lagersaldot visar 12 enheter, men på hyllan finns 8.
18. **Förstå:** Vad är skillnaden mellan *validitet* (*validity*) och *korrekthet* (*accuracy*)? Kan ett värde vara giltigt men ändå felaktigt?
19. **Förstå:** Boken beskriver tre inflytelserika ramverk med dimensioner: Strong-Wang, Thomas Redman och Larry English. Vad fokuserar Strong-Wang-ramverket på och vilka fyra kategorier delar det in dimensionerna i?
20. **Förstå:** Larry English delar in sina egenskaper i *inherent* och *pragmatic*. Vad är skillnaden mellan dem?
21. **Reflektera:** Vissa dimensioner går att mäta objektivt, medan andra är kontextberoende eller subjektiva. Ge ett exempel på vardera och resonera kring varför de subjektiva ändå kan vara viktiga.

## Del 5 - Metadata och standarder

22. **Förstå:** Boken skriver att "datakvalitet handlar om att uppfylla förväntningar" och att "metadata är ett primärt sätt att tydliggöra förväntningar". Förklara sambandet mellan metadata och datakvalitet.
23. **Förstå:** Hur kan ett *metadata repository* stödja arbetet med datakvalitet?
24. **Förstå:** Vad är ISO 8000 och hur definierar ISO kvalitetsdata? Vad menas med att data är *portabel*?

## Del 6 - Förbättringscykeln

25. **Förstå:** Kapitlet beskriver en förbättringscykel som kallas Shewhart/Deming-cykeln eller PDCA. Vad står förkortningen för och vad händer i varje steg när cykeln används för datakvalitet?
26. **Förstå:** Ge fyra exempel på händelser som gör att en ny förbättringscykel startar.
27. **Tillämpa:** Rita PDCA-cykeln som ett Mermaid-diagram och skriv en kort beskrivning av vad datakvalitetsteamet gör i varje steg.
28. **Reflektera:** Boken påstår att det är billigare att få data rätt från början än att rätta den i efterhand. Håller du med? Ge ett exempel från en egen eller påhittad verksamhet.

## Del 7 - Affärsregler

29. **Förstå:** Vad beskriver en *data quality business rule*? Hur skiljer den sig från en vanlig affärsregel?
30. **Tillämpa:** Para ihop regeltypen med rätt exempel.

    | Regeltyp | Exempel |
    |---|---|
    | 1. *Format compliance* | A. Ett personnummer får bara förekomma en gång i registret. |
    | 2. *Value domain membership* | B. En orderrads antal måste ligga mellan 1 och 999. |
    | 3. *Range conformance* | C. Ett telefonnummer ska skrivas som `070-123 45 67`. |
    | 4. *Uniqueness verification* | D. Fältet *län* får bara innehålla något av Sveriges 21 län. |
    | 5. *Consistency rules* | E. Postnumret måste stämma med orten i samma adress. |

31. **Tillämpa:** Formulera tre egna affärsregler för datakvalitet för en tabell med elever på en yrkeshögskola. Ange vilken regeltyp varje regel hör till.

## Del 8 - Vanliga orsaker till problem med datakvalitet

32. **Förstå:** Kapitlet delar in orsakerna till problem med datakvalitet i fem grupper. Vilka är de?
33. **Förstå:** Varför menar boken att bristande ledarskap är en av de vanligaste grundorsakerna till dålig datakvalitet?
34. **Förstå:** Vad är *field overloading* och varför leder det till problem?
35. **Förstå:** Vad kan hända om en databas inte upprätthåller *referential integrity*? Nämn minst tre konsekvenser.
36. **Förstå:** Beskriv de två typerna av oönskad dataduplicering: *single source - multiple local instances* och *multiple sources - single instance*.
37. **Reflektera:** Manuella *data patches* direkt i databasen avråds starkt. Varför? I vilka situationer är det ändå frestande att göra dem?
38. **Reflektera:** Om personalen belönas för snabbhet snarare än noggrannhet vid inmatning, vad blir effekten på datakvaliteten? Hur kan organisationen förändra det?

## Del 9 - Dataprofilering och databehandling

39. **Förstå:** Vad är *data profiling*? Nämn minst fyra typer av statistik som ett profileringsverktyg tar fram och vad varje typ hjälper till att upptäcka.
40. **Förstå:** Varför räcker det inte med resultatet från profileringsverktyget? Vem behöver tolka det?
41. **Förstå:** Förklara skillnaden mellan *data cleansing*, *data enhancement* och *data parsing*.
42. **Förstå:** Ge fyra exempel på hur data kan berikas (*enhance*).
43. **Reflektera:** Boken skriver att behovet av *data cleansing* helst ska minska över tid. Varför? Vad säger det om en organisation där tvättningen av data bara växer?

## Del 10 - Aktiviteter

44. **Förstå:** Innan ett program för datakvalitet startar ställs ett antal frågor för att förstå nuläget. Nämn minst fyra av dem.
45. **Förstå:** Vad är en *importance analysis* och vad blir resultatet av den?
46. **Förstå:** De flesta människor är inte vana vid att tänka på data i form av regler. Hur går det ändå att få fram affärsreglerna från verksamheten?
47. **Förstå:** Varför rekommenderar boken att en första kvalitetsbedömning (*initial data quality assessment*) ska vara liten och fokuserad? Beskriv stegen i bedömningen.
48. **Förstå:** Vilka hinder kan stå i vägen för förbättringsarbetet och hur kan de undvikas?
49. **Förstå:** Vilka faktorer bör vägas in vid beräkning av avkastningen (*return on investment*) på att åtgärda ett problem med datakvalitet?
50. **Förstå:** Regler och standarder för datakvalitet är en viktig form av metadata. Vilka egenskaper ska väldokumenterade regler ha?

## Del 11 - Mätning och uppföljning

51. **Förstå:** Vilka två lika viktiga skäl finns det att mäta datakvalitet löpande?
52. **Tillämpa:** En affärsregel testas 10 000 gånger och resultatet visar 560 avvikelser. Beräkna den giltiga och den ogiltiga datakvalitetsnivån i procent. Visa uträkningen.
53. **Tillämpa:** En kolumn innehåller 7 telefonnummer. Regeln säger att numret ska innehålla exakt 7 siffror. Tre av värdena bryter mot regeln. Vilken kvalitetsnivå har kolumnen? Vilken dimension mäts?
54. **Tillämpa:** I en tabell med 250 kundposter saknar 35 poster e-postadress och 15 poster är dubbletter. Beräkna kvalitetsnivån för fullständighet (*completeness*) respektive unikhet (*uniqueness*). Om tröskelvärdet för e-post är 98 %, klaras det?
55. **Förstå:** Beskriv vad en *data quality scorecard* är och vad den används till.

## Del 12 - Hantering av avvikelser och SLA

56. **Förstå:** Vad är syftet med att *diagnostisera* ett problem med datakvalitet? Vilka frågor ställs under diagnosen?
57. **Förstå:** Nämn de alternativa åtgärder som finns att välja mellan när orsaken till ett problem har hittats. Varför kan det ibland vara rätt att *inte* göra något alls?
58. **Förstå:** Varför ska beslut och åtgärder dokumenteras i ett ärendehanteringssystem (*incident tracking system*)? Vilken nytta har både datakvalitetsteamet och datakonsumenterna av det?
59. **Förstå:** Vad specificerar en SLA för datakvalitet? Nämn minst fem saker som ingår.
60. **Förstå:** Vad händer enligt boken om ett problem inte åtgärdas inom den tid som anges i SLA:n?

## Del 13 - Verktyg och tekniker

61. **Förstå:** Beskriv kort de fem typer av verktyg som kapitlet tar upp: profileringsverktyg, frågeverktyg, modellerings- och ETL-verktyg, regelmallar och metadata repositories.
62. **Förstå:** Ge minst fyra exempel på förebyggande åtgärder (*preventive actions*). Vad är en *data firewall*?
63. **Förstå:** Vad är skillnaden mellan *automated correction*, *manually directed correction* och *manual correction*? Varför bör manuell rättning helst undvikas? Vad krävs om den ändå görs?
64. **Förstå:** Vilka egenskaper ska ett effektivt mått för datakvalitet ha? Förklara särskilt varför ett mått som inte går att agera på (*controllability*) sannolikt inte är användbart.
65. **Förstå:** Vad är *statistical process control* (SPC) och vilket antagande bygger metoden på? Beskriv hur ett styrdiagram (*control chart*) ser ut och vad det betyder när ett värde hamnar utanför kontrollgränserna.
66. **Tillämpa:** Boken beskriver ett exempel där kvaliteten på en månadsfil sjunker i april, juli, oktober och januari. Vad visade sig vara rotorsaken? Vilken teknik för rotorsaksanalys skulle du välja för att hitta den? Varför?
67. **Förstå:** Nämn tre tekniker för rotorsaksanalys. Förklara kort Pareto-analys och fiskbensdiagram (Ishikawa).

## Del 14 - Införande, kultur och styrning

68. **Förstå:** Vilka faktorer bedöms i en *readiness assessment* för att se om organisationen är redo att arbeta med datakvalitet?
69. **Förstå:** Både boken och videon betonar att datakvalitet inte förbättras genom verktyg och begrepp, utan genom ett gemensamt förhållningssätt. Vad bör utbildningen av personalen fokusera på?
70. **Förstå:** Varför blir ett program för datakvalitet mer effektivt när det är en del av ett program för datastyrning (*data governance*)? Ge minst fyra exempel på hur styrningsorganisationen kan hjälpa till.
71. **Förstå:** Vad bör en policy för datakvalitet innehålla?
72. **Förstå:** Vilka övergripande kategorier av mått för datakvalitet nämns i kapitlet?

## Del 15 - Fördjupning och diskussion

> [!TIP]
> Dessa frågor passar bra att diskutera i grupp.

73. **Reflektera:** Tänk på en organisation du har arbetat i eller känner till. Vilka tecken på dålig datakvalitet har du sett? Vilken av de fem orsaksgrupperna tror du låg bakom?
74. **Reflektera:** Vem bör äga ansvaret för datakvaliteten: IT-avdelningen, verksamheten eller ett särskilt datakvalitetsteam? Motivera med stöd i kapitlet.
75. **Reflektera:** Data om kunders etnicitet eller psykografiska egenskaper nämns som exempel på berikning av data. Vilka etiska och juridiska frågor (till exempel kopplat till GDPR) behöver organisationen ta ställning till innan data berikas på det sättet?
76. **Reflektera:** Videon och boken beskriver datakvalitet som en ständigt pågående process snarare än ett projekt med ett slutdatum. Varför är det så? Vad betyder det för hur arbetet ska finansieras?
