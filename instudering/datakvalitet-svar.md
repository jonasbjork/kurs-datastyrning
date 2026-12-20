# Svarsstöd: Instuderingsfrågor om datakvalitet

> [!NOTE]
> Det här är ett stöd för läraren och för gemensam genomgång. Svaren är korta och pekar ut de nyckelpunkter som ett bra svar bör innehålla. Reflektionsfrågorna har inga givna svar, men här står vad ett bra resonemang bör ta upp.

## Del 1 - Varför datakvalitet spelar roll

1. Antagandet är att datan är tillförlitlig och av hög kvalitet. Det stämmer inte alltid, eftersom kvalitet inte uppstår av sig själv.
2. Bristande förståelse för effekterna av dålig datakvalitet, ofullständig dokumentation, brist på standarder och brist på styrning.
3. Felaktig fakturering, fler samtal till kundtjänst, förlorade affärsmöjligheter, försenad integration vid sammanslagningar, ökad risk för bedrägerier, felaktiga beslut och sämre kreditvärdighet.
4. Öka värdet av organisationens data, minska risker och kostnader, öka effektivitet och produktivitet samt skydda organisationens rykte.
5. Data av hög kvalitet är ett medel för att organisationen ska lyckas: bättre beslut, mindre risk, lägre kostnader och medarbetare som lägger tid på att använda datan i stället för att ifrågasätta den.

## Del 2 - Mål och principer

6. Ett styrt arbetssätt för data som passar sitt syfte, standarder för kvalitetskontroller i datans livscykel, processer för att mäta och rapportera samt att driva förbättringar i processer och system.
7. Fokus ska ligga på att förhindra att fel uppstår. Att rätta poster i efterhand löser inte orsaken och felen kommer tillbaka.
8. Ett symptom är det synliga felet (fel adress i en post). Rotorsaken är det som skapar felet (inmatningsformuläret saknar validering). Exemplet ska visa att problemet försvinner när rotorsaken tas bort.
9. Krav från regelverk, finansiell rapportering, affärspolicy, löpande drift och affärsstrategi. Masterdata används av många processer och system, så fel sprids brett.
10. Ett avtal gör förväntningarna mätbara, tydliggör ansvar och tidsgränser och ger möjlighet till eskalering.

## Del 3 - Vad är datakvalitet?

11. Dels egenskaperna hos data av hög kvalitet, dels de processer som används för att mäta och förbättra kvaliteten.
12. Kvaliteten avgörs av vad datan ska användas till. Data är av hög kvalitet om den passar sitt syfte (*fit for purpose*).
13. Exempel: Ekonomiavdelningen behöver bara kundens organisationsnummer och fakturaadress medan marknadsavdelningen behöver e-post och bransch. Saknas e-post är datan bra för ekonomi men dålig för marknad.
14. Förväntningarna uttalas sällan och de förändras över tid i takt med verksamheten.

## Del 4 - Dimensioner av datakvalitet

15. En mätbar egenskap hos data. Precis som ett föremål kan mätas i längd, bredd och höjd kan data mätas i fullständighet, unikhet och så vidare.
16. *Completeness* (andel lagrad data jämfört med 100 %), *uniqueness* (inget registreras mer än en gång), *timeliness* (datan representerar verkligheten vid den tidpunkt som krävs), *validity* (följer format, typ och intervall), *accuracy* (beskriver verkligheten korrekt) och *consistency* (ingen skillnad mellan olika representationer av samma sak).
17. a) Uniqueness. b) Validity. c) Timeliness (även accuracy kan försvaras). d) Completeness. e) Consistency. f) Accuracy.
18. Validitet handlar om att värdet följer reglerna för format och intervall. Korrekthet handlar om att värdet stämmer med verkligheten. Ja: ett korrekt formaterat telefonnummer kan tillhöra fel person.
19. Hur datakonsumenterna uppfattar datan. Kategorierna är *intrinsic*, *contextual*, *representational* och *accessibility*.
20. *Inherent* är oberoende av hur datan används. *Pragmatic* hänger ihop med presentation och användning och kan förändras beroende på användningen.
21. Objektivt: fullständighet, validitet. Subjektivt: användbarhet, rykte, trovärdighet. De subjektiva påverkar om datan faktiskt används och litas på.

## Del 5 - Metadata och standarder

22. Metadata beskriver vad datan representerar och vilka krav som gäller. Utan definitioner går det inte att avgöra om datan uppfyller förväntningarna.
23. Det kan lagra regler, mätresultat och dokumenterade problem så att de delas i hela organisationen.
24. ISO 8000 är den internationella standarden för datakvalitet. ISO definierar kvalitetsdata som "portabel data som uppfyller angivna krav". Portabel data kan separeras från den programvara som skapade den.

## Del 6 - Förbättringscykeln

25. Plan-Do-Check-Act. *Plan*: bedöm omfattning, påverkan och prioritet samt utvärdera alternativ. *Do*: åtgärda rotorsaker och planera övervakning. *Check*: övervaka kvaliteten mot kraven och tröskelvärdena. *Act*: hantera nya problem, varpå cykeln börjar om.
26. Mätvärden faller under tröskelvärden, nya datamängder undersöks, nya kvalitetskrav uppstår, affärsregler eller förväntningar ändras.
27. Exempel på diagram:

    ```mermaid
    flowchart LR
        P[Plan: analysera och prioritera] --> D[Do: åtgärda rotorsaker]
        D --> C[Check: mät mot tröskelvärden]
        C --> A[Act: hantera nya avvikelser]
        A --> P
    ```

28. Ett bra svar tar upp att fel sprids till fler system och beslut ju längre de lever, att efterhandsrättning är dyrare och att kvalitet som byggs in från början är ett tecken på mognad.

## Del 7 - Affärsregler

29. Den beskriver hur data ska vara beskaffad för att vara användbar inom organisationen. En vanlig affärsregel beskriver hur verksamheten ska fungera.
30. 1-C, 2-D, 3-B, 4-A, 5-E.
31. Exempel: personnummer måste vara unikt (*uniqueness verification*), e-post måste följa mönstret `namn@doman.se` (*format compliance*), startdatum måste ligga före slutdatum (*consistency rules*).

## Del 8 - Vanliga orsaker

32. Bristande ledarskap, inmatningsprocesser, databehandlingsfunktioner, systemdesign och problem som orsakas av att problem rättas.
33. Forskning visar att många problem beror på att organisationen saknar engagemang för datakvalitet, vilket i sin tur beror på brister i styrning och ledning. Skillnader i struktur, format och användning av värden är ofta ett större problem än enkla fel.
34. Att återanvända ett fält för andra syften än det var tänkt i stället för att ändra datamodellen. Resultatet blir inkonsekvent och förvirrande innehåll.
35. Dubbletter, föräldralösa rader (*orphan rows*) som ibland kommer med i rapporter, svårigheter att uppgradera och felaktig data när saknade värden får standardvärden.
36. *Single source - multiple local instances*: samma kund finns i flera tabeller i samma databas. *Multiple sources - single instance*: samma objekt har flera auktoritativa källor eller *systems of record*.
37. De görs i all hast, saknar ofta kontroller och spårbarhet och kan orsaka nya fel. Frestelsen kommer vid akuta lägen, till exempel innan en rapport ska levereras.
38. Fler inmatningsfel. Organisationen kan införa incitament för kvalitet, utbildning och kontroller vid inmatning.

## Del 9 - Dataprofilering och databehandling

39. Analys av data med statistiska tekniker. Antal null-värden, max- och minvärden, max- och minlängd, frekvensfördelning och datatyp/format.
40. En analytiker behöver tolka resultaten för att bekräfta kända samband och hitta dolda mönster.
41. *Cleansing* rättar data så att den följer standarder. *Enhancement* lägger till attribut som ökar värdet. *Parsing* delar upp data enligt regler, till exempel ett namn i förnamn och efternamn.
42. Tidsstämplar, revisionsdata (*audit data*), referensvokabulärer, kontextinformation, geografisk information, demografisk och psykografisk information.
43. När rotorsakerna åtgärdas ska behovet minska. En växande tvätt tyder på att organisationen bara behandlar symptomen.

## Del 10 - Aktiviteter

44. Vad menar intressenterna med hög kvalitet? Vilken påverkan har dålig kvalitet? Hur stödjer bättre data strategin? Vilka prioriteringar driver behovet? Hur hög är toleransen för dålig kvalitet? Vilken styrning finns och vad behövs mer?
45. En analys av vilken data som är viktigast, baserat på till exempel regelkrav, finansiellt värde och påverkan på kunder. Resultatet är en rangordnad lista.
46. Genom att fråga om krav, problem och hur de känner igen dålig data. Att dela resultat från bedömningar ger också nya perspektiv.
47. Ett litet fokus ger snabba och tydliga resultat. Stegen: definiera mål, identifiera data, identifiera användning och konsumenter, identifiera risker, inspektera datan mot regler, fördjupa analysen, möt dataförvaltare och experter samt använd resultaten för en åtgärdsplan.
48. Systembegränsningar, datans ålder, pågående projekt som använder tveksam data och motstånd mot förändring. De undviks med specifika, uppnåeliga mål kopplade till affärsvärde.
49. Datans viktighet, mängd och ålder, antal påverkade processer och personer, risker, kostnad för att åtgärda rotorsaken och kostnad för tillfälliga lösningar.
50. Konsekvent dokumenterade, definierade utifrån dimensioner, kopplade till affärspåverkan, testade mot verklig data, bekräftade av experter och tillgängliga för alla datakonsumenter.

## Del 11 - Mätning och uppföljning

51. Att informera användarna om kvalitetsnivån och att hantera risker från förändringar i processer.
52. Giltig nivå: (10 000 - 560) / 10 000 = 94,4 %. Ogiltig nivå: 560 / 10 000 = 5,6 %.
53. 4 / 7 = 57,1 %. Dimensionen som mäts är validitet (formatet).
54. Fullständighet: (250 - 35) / 250 = 86 %. Unikhet: (250 - 15) / 250 = 94 %. Nej, 86 % klarar inte tröskelvärdet 98 %.
55. En översikt med poäng för olika mått, rapporterad till olika nivåer i organisationen och jämförd med tröskelvärden.

## Del 12 - Hantering av avvikelser och SLA

56. Att granska symptomen, spåra datans härkomst (*lineage*), hitta var felet uppstod och identifiera rotorsaker. Har miljön ändrats? Har processer bidragit? Kommer felet från extern data?
57. Åtgärda icke-tekniska orsaker, ändra system, införa kontroller, utöka övervakningen, rätta data direkt eller inte göra något. Att avstå kan vara rätt när kostnaden för åtgärden är större än värdet.
58. Det ger insikt om orsaker och kostnader, mått på hur väl arbetsflödet fungerar och hjälper konsumenterna att förstå datan de analyserar.
59. Vilka dataelement som omfattas, affärspåverkan, dimensioner, förväntningar, mätmetoder, tröskelvärden, vilka förvaltare som ska meddelas, tidsgränser för åtgärd samt eskalering, belöningar och sanktioner.
60. Ärendet eskaleras uppåt i lednings- och styrningskedjan enligt SLA:n.

## Del 13 - Verktyg och tekniker

61. Profilering ger översiktlig statistik. Frågeverktyg används för djupare analys. Modellerings- och ETL-verktyg påverkar kvaliteten direkt. Regelmallar fångar förväntningar och överbryggar mellan verksamhet och teknik. Metadata repositories gör regler och resultat tillgängliga.
62. Inmatningskontroller, utbildning av dataproducenter, regler som upprätthålls, krav på leverantörer, styrning och förvaltarskap samt formell ändringshantering. En *data firewall* är en tabell med alla kvalitetsregler som kontrollerar datan i en process och larmar om kvaliteten faller under ett tröskelvärde.
63. Automatisk: rättas utan mänsklig inblandning. Manuellt styrd: verktyget föreslår, en person granskar. Manuell: en person rättar. Manuell rättning är långsam och riskfylld. Om den görs ska det ske via ett gränssnitt med kontroller som lämnar ett revisionsspår.
64. Mätbarhet, affärsrelevans, acceptans, ansvar och förvaltarskap, styrbarhet och trendanalys. Ett mått som inte går att agera på leder inte till förbättring.
65. En metod för att styra processer genom att analysera variation. Antagandet är att en konsekvent process med konsekventa indata ger konsekventa utdata. Ett styrdiagram är en tidsserie med en mittlinje för medelvärdet samt övre och undre kontrollgränser. Ett värde utanför gränserna tyder på en särskild orsak som behöver utredas.
66. Teamet som levererade filen hade också ansvar för kvartalsboksluten, så filen kom sent. Rotorsaken var en konkurrerande prioritering. Rimliga val av teknik: processanalys, track and trace eller fem varför.
67. Pareto-analys, fiskbensdiagram, track and trace, processanalys och fem varför. Pareto: 80 % av problemen kommer ofta från 20 % av orsakerna. Fiskbensdiagram: orsaker grupperas i kategorier som leder fram till problemet.

## Del 14 - Införande, kultur och styrning

68. Ledningens engagemang, organisationens förståelse för sin datakvalitet, datans faktiska tillstånd, risker samt kulturell och teknisk mognad.
69. Vanliga orsaker till dataproblem, samband i organisationens dataekosystem, konsekvenser av dålig datakvalitet, behovet av ständig förbättring och att bli *data-lingual*.
70. Styrningen kan sätta prioriteringar, samordna rätt personer, utveckla standarder, rapportera mätningar, främja kunskapsdelning, ta fram policyer, följa upp och lösa konflikter.
71. Syfte, omfattning och tillämpning, definitioner, ansvar för programmet och andra intressenter samt rapportering och införande.
72. Avkastning (ROI), kvalitetsnivåer, trender, mått på ärendehantering, uppfyllelse av SLA och utrullning av kvalitetsplanen.

## Del 15 - Fördjupning och diskussion

73. Ett bra svar kopplar konkreta symptom till en av de fem orsaksgrupperna.
74. Kapitlet pekar på delat ansvar: processägare ansvarar för datan i sina processer, systemägare för systematiska kontroller och datakvalitetsteamet samordnar inom ramen för datastyrningen.
75. Ett bra svar tar upp känsliga personuppgifter enligt GDPR, rättslig grund, ändamålsbegränsning, dataminimering och risken för diskriminering.
76. Data, processer och krav förändras hela tiden. Därför behövs löpande finansiering av driften och inte bara projektpengar.
