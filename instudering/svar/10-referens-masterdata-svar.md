# Svarsstöd: Instuderingsfrågor om referensdata och masterdata

> [!NOTE]
> Det här är ett stöd för läraren och för gemensam genomgång. Svaren är korta och pekar ut de nyckelpunkter som ett bra svar bör innehålla. Reflektionsfrågorna och de flesta tillämpningsfrågorna har inga givna svar, men här står vad ett bra resonemang bör ta upp. Sidhänvisningarna gäller DMBOK, kapitel 10 (s. 347-380).

## Del 1 - Inledning och drivkrafter

1. Kundlistor, geografiska platskoder, listor över affärsenheter, leveransalternativ, artikellistor, kostnadsställen i redovisningen och myndigheters skattekoder (s. 347).
2. Projekt, initiativ, företagsförvärv och sammanslagningar gör att flera system utför i princip samma funktioner, isolerade från varandra. Det leder oundvikligen till skillnader i datastruktur och datavärden mellan systemen, vilket ökar både kostnader och risker (s. 348).
3. Användare tar för givet att "kund" eller "produkt" betyder samma sak och har samma värden överallt. Först när två rapporter visar olika antal kunder upptäcker de att datan inte är samordnad.
4. Att möta organisationens datakrav: flera områden behöver samma datamängder och måste kunna lita på att de är kompletta, aktuella och konsekventa. Att hantera datakvalitet: inkonsekvenser leder till felaktiga beslut och missade möjligheter. Att hantera kostnaderna för dataintegration: nya källor blir dyrare att integrera utan masterdata. Att minska risk: masterdata kan förenkla arkitekturen för datadelning (s. 349).
5. Att möta datakrav i flera initiativ och minska riskerna och kostnaderna för integration genom konsekvent referensdata samt att hantera kvaliteten på referensdatan (s. 349).
6. Transaktionsdata får sin mening av referens- och masterdata. En försäljningssiffra går inte att analysera per kund, produkt eller region om kunderna, produkterna och regionerna är definierade olika i olika system.
7. Ett enklare IT-landskap, bättre effektivitet och produktivitet och i förlängningen en bättre kundupplevelse (s. 349).
8. Ett bra svar tar upp konkreta följder, till exempel att en elev som bytt namn eller adress får fakturor eller kallelser till fel adress, att antalet aktiva elever skiljer sig mellan rapporter till myndigheter och interna rapporter, att en avhoppad elev fortfarande har åtkomst till lärplattformen och att kalkylarket blir en okontrollerad kopia med personuppgifter.

## Del 2 - Kontextdiagrammet

9. Att hantera delad data för att nå organisationens mål, minska riskerna med redundant data, säkerställa högre kvalitet och minska kostnaderna för dataintegration (s. 348).
10. Möjliggöra delning av informationstillgångar mellan verksamhetsområden och applikationer. Tillhandahålla en auktoritativ källa till avstämd och kvalitetsbedömd master- och referensdata. Sänka kostnader och komplexitet genom standarder, gemensamma datamodeller och integrationsmönster.
11. Identifiera drivkrafter och krav (P), validera datadefinitioner (C), utvärdera och bedöma datakällor (P), definiera arkitekturen (D), modellera data (D), definiera förvaltnings- och underhållsprocesser (C), fastställa styrningspolicyer (C) och införa tjänster för datadelning och integration (D, O), vilket omfattar att skaffa datakällor för delning och att publicera referens- och masterdata.
12. Indata: affärsmässiga drivkrafter, tvärfunktionella krav, branschstandarder, dataordlista (*data glossary*), köpt eller öppen data och kodlistor samt affärsregler. Leveranser: krav på master- och referensdata, datamodeller och integrationsmönster, tillförlitlig referens- och masterdata och återanvändbara datatjänster.
13. Tekniker: avtal om användningsvillkor (*conditions-of-use agreements*), korsreferenser för affärsnycklar och analys av processloggar. Verktyg: verktyg för datamodellering, metadataförråd, verktyg för dataprofilering och datakvalitet, integrationsverktyg, MDM-plattformar och arkitektur för datadelning och integration.
14. Datakvalitet och efterlevnad, förändringsaktivitet i data, datakonsumtion och tjänster, tillgänglighet för datadelning, täckning av dataförvaltare samt volym och användning av datadelning.
15. Leverantörer: ämnesexperter, dataförvaltare, applikationsutvecklare, dataleverantörer, verksamhetsanalytiker och systemanalytiker för infrastruktur. Deltagare: dataanalytiker, datamodellerare, dataförvaltare, dataintegratörer, dataarkitekter och analytiker för datakvalitet. Konsumenter: analytiker för masterdata, dataintegratörer, dataarkitekter, applikationsanvändare, applikationsutvecklare och lösningsarkitekter. Dataförvaltare, applikationsutvecklare och dataintegratörer förekommer i mer än en grupp.

## Del 3 - Mål och principer

16. Att organisationen har kompletta, konsekventa, aktuella och auktoritativa master- och referensdata i alla processer, att datan kan delas mellan funktioner och applikationer och att kostnaden och komplexiteten minskar genom standarder, gemensamma datamodeller och integrationsmönster (s. 349-350).
17. *Shared data*: datan ska hanteras så att den kan delas i hela organisationen. *Ownership*: datan tillhör organisationen, inte en applikation eller avdelning. *Quality*: kräver löpande övervakning av datakvalitet och styrning. *Stewardship*: verksamhetens dataförvaltare ansvarar för kvaliteten på referensdata. *Controlled change*: ändringar sker under kontroll och går att återställa. *Authority*: masterdata kopieras bara från *System of Record* (s. 350).
18. Organisationen. Eftersom datan delas så brett påverkar varje fel många processer och system, därför krävs en hög nivå av förvaltning.
19. Matchningar kan visa sig vara fel. Om två kunder har slagits ihop felaktigt måste det gå att dela upp dem igen, annars sprids felet vidare och historiken går förlorad.
20. Ändringar ska följa en definierad process och godkännas och kommuniceras innan de genomförs.
21. För att det ska finnas en tydlig auktoritativ källa och för att undvika att kopior av kopior sprids med olika värden. Ett *System of Reference* kan behövas för att dela masterdatan i organisationen.
22. Ett bra svar nämner främst *controlled change* (ingen process, inget godkännande, ingen kommunikation), *ownership* (avdelningen behandlar datan som sin egen) och *shared data*. Följder kan vara att rapporter mellan avdelningar inte går att jämföra, att integrationer slutar fungera och att kunder klassificeras olika.

## Del 4 - Skillnaden mellan masterdata och referensdata

23. Metadata, referensdata, *enterprise structure data*, *transaction structure data*, *transaction activity data* och *transaction audit data* (s. 350).
24. Referensdata (kod- och beskrivningstabeller), *enterprise structure data* (till exempel kontoplanen) och *transaction structure data* (till exempel kundidentifierare, det som måste finnas för att en transaktion ska kunna ske: produkter, kunder, leverantörer).
25. Den data som ger sammanhang åt affärsaktiviteter i form av gemensamma och abstrakta begrepp. Den omfattar detaljer (definitioner och identifierare) om interna och externa objekt i affärstransaktioner, till exempel kunder, produkter, anställda, leverantörer och kontrollerade domäner (kodvärden) (s. 351).
26. Som de centrala affärsobjekt som används i olika applikationer, tillsammans med deras metadata, attribut, definitioner, roller, kopplingar och taxonomier. Det är de "saker" som betyder mest för organisationen: de som registreras i transaktioner, rapporteras, mäts och analyseras.
27. Entitetsupplösning (*entity resolution*), även kallad identitetshantering (*identity management*): att avgöra och hantera vilka poster i olika system som avser samma verkliga entitet.
28. Båda ger sammanhang åt transaktionsdata, båda gör att datan går att förstå och båda är delade resurser som ska hanteras på organisationsnivå. Referensdata ger dessutom sammanhang åt masterdata.
29. Referensdata är mindre föränderlig, mindre komplex, har färre kolumner och rader och kräver ingen entitetsupplösning. Masterdata kräver matchning, sammanslagning och länkning (s. 351-352).
30. MDM handlar om kontroll över värden och identifierare för masterdata, med målet att de mest korrekta och aktuella uppgifterna om centrala affärsentiteter används konsekvent och att riskerna med tvetydiga identifierare minskar. RDM handlar om kontroll över definierade domänvärden och deras definitioner, med målet att organisationen har en komplett uppsättning korrekta och aktuella värden för varje begrepp (s. 352).
31. Identifierare som används för mer än en instans av en entitet och identifierare som pekar på mer än en entitet.
32. En del referensdata kommer utifrån, en del korsar interna gränser och ägs inte av någon enskild avdelning och en del skapas lokalt men har värde i andra delar av organisationen. Utan tydligt ansvar uppstår skillnader, till exempel att två affärsenheter klassificerar samma begrepp med olika värden.
33. 1-C, 2-A, 3-E, 4-B, 5-D, 6-F.

## Del 5 - Referensdata och dess struktur

34. Data som används för att karakterisera eller klassificera annan data eller för att koppla data till information utanför organisationen. Klassificering: orderstatus (Ny, Pågår, Stängd, Makulerad). Extern information: landskoder (DE, US, TR) (s. 352).
35. Kodtabeller i relationsdatabaser som kopplas med främmande nycklar, system för referensdatahantering som hanterar tillåtna, framtida och utfasade värden och mappningsregler samt metadata för objektattribut som anger tillåtna värden för API:er och användargränssnitt (s. 352-353).
36. Källan, till exempel vilken organisation som styr en branschstandard (s. 353).
37. Listor, korsreferenslistor, taxonomier och ontologier.
38. Ett kodvärde och en beskrivning. Koden är den primära identifieraren som används i andra sammanhang, beskrivningen säger vad koden står för och kan visas i stället för koden. Definitionen ger mer information än etiketten och syns oftast i hjälpfunktioner, inte i rapporter eller rullgardinslistor.
39. Att det kan finnas en konflikt mellan standarder och användbarhet. Standarden ISO 3166 säger GB, men UK är vanligare i vardagen. Kraven behöver balansera de två.
40. En för detaljerad lista ger kvalitetsproblem och svårigheter för tillfälliga användare, en för grov lista hindrar specialister från att registrera tillräckligt detaljerat. Kapitlet rekommenderar separata men relaterade listor i stället för en enda standardlista för alla (s. 353-354).
41. Utan definitionerna är skillnaden mellan till exempel *Resolved* och *Fulfilled* oklar för den som inte känner systemet. När koderna styr mått och analyser leder otydliga definitioner till felaktiga slutsatser.
42. En lista som översätter mellan olika kodlistor för samma begrepp, på samma eller olika detaljnivå. Tabell 19 visar att samma delstat har olika koder hos postverket (USPS), i FIPS och i ISO.
43. De översätter samma begrepp mellan olika representationer, i det här fallet språk och teckenuppsättningar. En denormaliserad struktur gör det lättare att förstå sambanden (s. 354).
44. En struktur som fångar information på olika nivåer av detaljering, till exempel ZIP-kod, ort, county och delstat. Den kan lagras som en rekursiv relation där varje rad har en kod, en beskrivning och en kod till sin förälder (s. 355).
45. En ontologi används bland annat för att hantera webbinnehåll. Den karakteriserar annan data eller kopplar den till information utanför organisationen, vilket är definitionen av referensdata. Den kan också ses som metadata. Värdena behöver vara kompletta, aktuella och tydligt definierade (s. 355-356).
46. Ett bra svar har koder, korta beskrivningar och definitioner som går att förstå utan att känna systemet, till exempel Inkommen, Under handläggning, Komplettering begärd, Behörig, Antagen, Reserv, Ej behörig och Återtagen. Definitionerna ska göra det tydligt vad som skiljer närliggande statusar åt.
47. Exempel: Stockholms län har länsbokstav AB och länskod 01, Uppsala län C och 03, Skåne län M och 12 och Västra Götalands län O och 14. Länsbokstäverna är i dag mest historiska, medan SCB:s länskoder används i statistik. Ett bra svar kan också nämna ISO 3166-2 (till exempel SE-AB).
48. Diagrammet ska visa en tydlig hierarki med minst tre nivåer där varje nod bara har en förälder, till exempel Livsmedel, Mejeri, Ost och Hårdost.

## Del 6 - Olika slags referensdata

49. Referensdata som organisationen skapar för egna processer och applikationer och som ofta växer fram organiskt. Dataförvaltarna måste balansera behovet av gemensamma ord för samma sak mot behovet av flexibilitet där processerna faktiskt skiljer sig (s. 356).
50. Datamängder som skapas och underhålls av branschorganisationer eller myndigheter för att ge en gemensam standard för viktiga begrepp. När alla kodar på samma sätt går data att förstå, jämföra och dela.
51. ICD ger ett gemensamt sätt att klassificera diagnoser och behandlingar. Om varje läkare och sjukhus hade egna koder skulle det vara nästan omöjligt att se trender och mönster i hälsa och vård.
52. Data som möjliggör klassificering och analys utifrån geografi, till exempel folkräkningsrapporter om befolkningstäthet och demografiska förändringar eller väderhistorik kopplad till geografiska områden för lagerstyrning och kampanjplanering (s. 356).
53. Data som behövs för gemensamma beräkningar, till exempel tidsstämplade växelkurstabeller. Den förändras ofta, så att underhålla den internt leder lätt till fördröjningar. Externa leverantörer garanterar att den är komplett och korrekt (s. 357).
54. Referensdata förändras över tid och finns överallt, så härkomst och aktualitet måste gå att följa. Attributen är formellt namn, internt namn, dataleverantör, leverantörens källa, leverantörens senaste versionsnummer och versionsdatum, internt versionsnummer, datum för senaste avstämning mot den externa källan och datum för senaste interna ändring.
55. Extern: data från en extern part, till exempel ISO. Intern: en avdelning inom organisationen. *External - extended*: data från en extern part som sedan har utökats och ändrats internt.
56. 1-C, 2-D, 3-B, 4-A.
57. Ett bra svar fyller i alla rader i tabell 23, till exempel formellt namn ISO 3166-1 *Codes for the representation of names of countries and their subdivisions*, internt namn Landskoder - ISO, leverantören ISO (eller *external - extended* om svenska landsnamn har lagts till), ISO:s webbplats som källa och datum för när listan senast stämdes av mot ISO.

## Del 7 - Masterdata och centrala begrepp

58. Data om affärsentiteter som ger sammanhang åt affärstransaktioner och analyser. En entitet är ett verkligt objekt (person, organisation, plats eller sak). En entitetsinstans är representationen av en entitet i form av data eller en post (s. 357).
59. Parter (individer och organisationer och deras roller), produkter och tjänster, finansiella strukturer och platser (s. 358).
60. *System of Record* är det auktoritativa system där datan skapas eller underhålls enligt definierade regler, till exempel ett ERP-system för kunder. *System of Reference* är ett auktoritativt system där konsumenter hämtar tillförlitlig data även om den inte skapades där, till exempel en MDM-applikation, ett nav för datadelning eller ett datalager.
61. Den bästa versionen av sanningen, baserad på automatiska regler och manuell förvaltning. Kallas också *Single View* eller *360° View*.
62. De poster i en *Trusted Source* som representerar de mest korrekta uppgifterna om en entitet. Begreppet antyder en enda, fullständig sanning, men data från olika system går inte alltid att förena och resultatet är sällan hundra procent komplett och korrekt. Att lova "gyllene" data som inte är det kan undergräva förtroendet (s. 358-359).
63. *Trusted Source* betonar hur datan definieras och hanteras för att nå "den bästa version vi har". Det tillåter olika perspektiv: ekonomi och aktuarier ser på en kund på ett annat sätt än marknadsföring och dataförvaltarna kan definiera flera perspektiv.
64. En teknikstödd disciplin där verksamhet och IT tillsammans säkerställer enhetlighet, korrekthet, förvaltning, semantisk konsekvens och ansvar för organisationens gemensamma masterdata. Det är människor, processer och teknik. Ett MDM-verktyg garanterar inte att masterdatan hanteras rätt (s. 359).
65. Vilka roller, organisationer, platser och saker som återkommer, vilken data som beskriver dem, hur datan definieras och struktureras, var den skapas, lagras och används, hur den förändras genom systemen, vem som använder den och till vad samt vilka kriterier som används för att bedöma kvalitet och tillförlitlighet.
66. Människor representerar liknande begrepp på olika sätt, avstämning mellan representationerna är inte enkel och informationen förändras över tid. Organisationer med behov av MDM har redan ett komplext systemlandskap. Genom att börja smått med en domän och några attribut går det att lära sig och bygga ut stegvis (s. 360).
67. Identifiera källor som ger en heltäckande bild, utveckla regler för matchning och sammanslagning, ta fram ett sätt att hitta och återställa felaktigt matchad data och ta fram ett sätt att distribuera tillförlitlig data till systemen.
68. Fastställa sammanhang och definitioner, identifiera flera instanser av samma entitet och bygga identifierare och korsreferenser, stämma av och konsolidera data till en masterpost, identifiera och rätta felaktigt matchade poster, ge åtkomst till tillförlitlig data och se till att masterdatan faktiskt används.
69. Ett bra svar konstaterar att varje system kan vara *System of Record* för sin del av informationen, men att folkbokföringsuppgifter som namn och adress egentligen kommer från Skatteverket. Ett *System of Reference*, till exempel ett gemensamt invånarregister, kan behövas för att alla system ska använda samma grunduppgifter. Svaret bör också ta upp sekretess mellan förvaltningar och att all data inte får delas.

## Del 8 - Processteg i MDM

70. Hantering av datamodellen, datainsamling, validering, standardisering och berikning, entitetsupplösning samt datadelning och förvaltning (s. 360-361).
71. Diagrammet ska visa de fem stegen i ett flöde, gärna med datamodellen som grund för de andra stegen. Exempel:

    ```mermaid
    flowchart LR
        A[Hantering av datamodell] --> B[Datainsamling]
        B --> C[Validering, standardisering och berikning]
        C --> D[Entitetsupplösning]
        D --> E[Datadelning och förvaltning]
        E -. återkoppling .-> B
    ```

72. Termer och definitioner som bara är begripliga inom ett visst källsystem. Modellen ska använda definitioner som gäller för hela verksamheten, oberoende av vilket system som levererar värdena (s. 361).
73. Exempel: kolumnen `kund` betyder den som betalar i ekonomisystemet men den som tar emot leveransen i lagersystemet, eller `status` betyder kontraktsstatus i ett system och betalningsstatus i ett annat.
74. Ta emot förfrågningar om nya källor, göra snabba matchnings- och kvalitetsbedömningar med profileringsverktyg, bedöma och kommunicera integrationens komplexitet, testa insamlingen och dess påverkan på matchningsregler, fastställa kvalitetsmått, bestämma vem som ansvarar för kvaliteten och slutföra integrationen (s. 362).
75. Validering: hitta data som bevisligen är fel eller troligen är standardvärden, till exempel uppenbart falska e-postadresser. Standardisering: anpassa till standardvärden, format och fält, till exempel landskoder och telefonnummer. Berikning: lägga till attribut som underlättar matchning, till exempel DUNS-nummer för företag.
76. Adresserna har fått samma format, postnumret har lagts till och telefonnumren har standardiserats med landskod. Det gör att poster 234 och 345 får identiska värden i fler fält, vilket ger högre likhet vid matchningen.
77. Ett bra svar väljer ett format och motiverar det, till exempel det internationella formatet E.164 utan mellanslag (`+46701234567`) för lagring och ett läsbart format för visning. Det sista numret saknar plustecken, vilket visar varför validering behövs.

## Del 9 - Entitetsupplösning och identitetshantering

78. Processen att avgöra om två referenser till verkliga objekt avser samma objekt eller olika objekt. Den är avgörande eftersom matchning och sammanslagning är det som bygger upp masterdatamängden (s. 362-363).
79. Falsk positiv: två referenser som inte är samma entitet kopplas till samma identifierare, vilket ger en identifierare för flera verkliga entiteter. Falsk negativ: två referenser till samma entitet kopplas inte ihop, vilket ger flera identifierare för samma entitet.
80. Graden av likhet mellan två poster poängsätts, ofta genom viktad ungefärlig matchning av attributvärden. Om poängen överstiger tröskelvärdet räknas posterna som samma entitet.
81. Deterministiska algoritmer bygger på definierade mönster och regler och ger alltid samma resultat. De fungerar bra direkt men är bara så bra som de situationer reglerna förutser. Probabilistiska algoritmer bygger på statistik och träningsdata. Resultaten är inte alltid förutsägbara, men precisionen kan förbättras med mer data (s. 363).
82. Matchningsbeslut kan visa sig vara fel och måste då kunna ångras. Historiken gör det också möjligt att följa upp matchningsgraden och förbättra reglerna (s. 364).
83. *Duplicate identification*: hittar möjliga dubbletter utan att agera automatiskt, dataförvaltare beslutar från fall till fall. *Match-link*: korsrefererar poster till en masterpost utan att ändra innehållet i posterna. *Match-merge*: slår ihop posterna till en enda avstämd och heltäckande post (s. 364-365).
84. *Match-merge* kräver regler för vilket fält från vilken källa som är mest tillförlitligt, reglerna kan ändras när nya källor tillkommer och en felaktig sammanslagning är dyr att återställa. *Match-link* påverkar bara korsreferensregistret och är därför lättare att införa och ångra.
85. En unik identifierare som MDM-lösningen tilldelar avstämda poster. Om flera lösningar skapar globala id finns risk för dubbletter. Det svåra är att behålla rätt globalt id när poster delas upp och slås ihop igen (s. 365).
86. Att hantera kopplingen mellan källsystemens id och det globala id:t, inklusive historik över kopplingarna och uppslagstjänster för integration.
87. Att skapa och underhålla relationer mellan masterposter för entiteter som har verkliga relationer, till exempel ägarskap mellan bolag eller att en person arbetar på ett företag. *Affiliation relationships* är flexibla men kräver mer programmering. *Parent-child relationships* kräver mindre logik men blir problematiska när relationerna ändras (s. 365-366).
88. För att lösa fall där data matchats fel och för att lärdomarna från förvaltningen ska förbättra algoritmerna och minska det manuella arbetet.
89. Poster 234 och 345 har samma adress och samma telefonnummer och "J. Smith" är förenligt med "Jane Smith". Post 123 saknar telefonnummer och har förnamnet John. Beslutet är inte helt säkert: "J." kan lika gärna stå för John och personerna bor på samma adress. Därför behövs historik så att beslutet kan ändras.
90. a) Falsk positiv. b) Falsk negativ. c) *Match-link*. d) *Match-merge*.
91. Ett bra svar tar med personnummer som starkaste fält, kompletterat med namn, födelsedatum och e-post. En deterministisk regel kan vara att samma personnummer ger en matchning. Osäkra fall, till exempel samordningsnummer, reservnummer eller avvikande namn, ska gå till manuell granskning hos en dataförvaltare i stället för att slås ihop automatiskt.
92. Ett bra resonemang konstaterar att personnummer är ett starkt id och att byte av efternamn är vanligt, till exempel vid giftermål eller namnbyte. Det problematiska är att låta antaganden om kön styra sannolikheten: det bygger på stereotyper om vem som byter namn och kan ge felaktiga beslut för till exempel personer som ändrar juridiskt kön eller par av samma kön. Svaret kan koppla till dataetiken i kapitel 2.

## Del 10 - Domäner för masterdata

93. Data om individer, organisationer och deras roller i affärsrelationer. Handel: kunder, anställda, leverantörer, partner och konkurrenter. Offentlig sektor: medborgare. Rättsväsende: misstänkta, vittnen och brottsoffer. Ideella organisationer: medlemmar och givare. Vård: patienter och vårdgivare. Utbildning: studerande och lärare (s. 366).
94. Att ha fullständig och korrekt information om varje kund. CRM måste kunna avgöra om data från olika system gäller en eller flera kunder, lösa motstridiga värden och visa den aktuella kunskapen om kunden.
95. Komplexa roller och relationer, svårigheter med unik identifiering, många och olika datakällor, många mobila och sociala kanaler, datans betydelse och kundernas förväntningar på hur de vill bli bemötta (s. 366-367).
96. Affärsenheter, kostnadsställen, resultatenheter, konton i huvudboken, budgetar, prognoser och projekt. Ett ERP-system är ofta navet för kontoplanen (s. 367).
97. Data om avtal, regelverk och andra juridiska frågor. Den kan användas för att jämföra avtal med olika leverantörer av samma tjänst, förhandla bättre eller samla avtal i ramavtal.
98. PLM hanterar en produkts hela livscykel från idé till avveckling. PDM stödjer konstruktion och tillverkning med ritningar, recept, rutiner och strukturlistor. ERP fokuserar på artikelnummer (SKU) för order och lager. MES fokuserar på råvaror, halvfabrikat och färdiga varor. CRM innehåller produktfamiljer, varumärken, säljare, distrikt och kampanjer (s. 367-368).
99. Platsdata kan vara både referensdata och masterdata. Referensdata är geopolitisk data som länder, regioner, kommuner, postnummer och koordinater, som sällan ändras och ändras av externa organisationer. Masterdata är adresser till parter och organisationens egna anläggningar, som ändras oftare (s. 368).
100. Auktoritativa förteckningar över entiteter som organisationer kan köpa och använda, till exempel Dun & Bradstreets företagskatalog och American Medical Associations förteckning över förskrivare (s. 368-369).
101. Varje källa jämförs med varje annan: n(n-1)/2 = 5 x 4 / 2 = 10. Med en referenskatalog jämförs varje källa bara med katalogen, alltså 5. Med tio källor blir det 45 jämförelsepunkter mot 10.
102. Exempel är Bolagsverkets register (organisationsnummer, firma, säte, företrädare), SCB:s företagsregister (bland annat SNI-kod och arbetsställen) och SPAR, Statens personadressregister (namn och folkbokföringsadress). Ett bra svar tar också upp att användningen styrs av lagar och avtal.
103. Samma person har flera roller med olika id i HR-systemet, kassasystemet och kundklubben. Risker är dubbletter, felaktiga utskick, att personalrabatter och kundklubbsförmåner blandas och att uppgifter delas mellan HR och marknadsföring utan rättslig grund. En lösning är en partsmodell där personen är en entitet med flera roller, kopplad via ett globalt id, samtidigt som åtkomsten styrs per roll.

## Del 11 - Arkitektur för datadelning

104. HR-systemet för anställda, CRM-systemet för kunder och ERP-systemet för ekonomi och produkter (s. 369).
105. Ett nav för masterdata i mitten och källsystem, applikationer och datalager som ekrar. Varje system integreras bara med navet i stället för med varje annat system, vilket minskar antalet integrationspunkter.
106. *Registry*: ett index som pekar på masterdata i källsystemen. Lätt att införa, men kräver komplexa frågor och affärsregler på flera ställen. *Transaction Hub*: applikationerna läser och uppdaterar masterdata i navet, som är *System of Record*. Bättre styrning och en konsekvent källa, men dyrt att ta bort uppdateringsfunktionerna ur befintliga system. *Consolidated*: källsystemen behåller sin masterdata, men den konsolideras i ett gemensamt förråd som blir *System of Reference*. Ger en helhetsbild med begränsad påverkan på källsystemen, men innebär kopiering och fördröjning (s. 369-370).
107. Diagrammen ska visa att uppdateringar sker i källsystemen vid *Registry* och *Consolidated* men i navet vid *Transaction Hub*. Vid *Registry* innehåller navet bara pekare, vid *Consolidated* en kopia. Exempel för *Consolidated*:

    ```mermaid
    flowchart LR
        CRM[CRM - System of Record] -->|replikering| HUB[(Masterdatanav - System of Reference)]
        ERP[ERP - System of Record] -->|replikering| HUB
        HUB --> DW[Datalager]
        HUB --> APP[Applikationer]
    ```

108. MDS: *Master Data Sharing Hub*. LDS: *Local Data Sharing Hub*. ODS: *Operational Data Store*. DW: *Data Warehouse*. DM: *Data Mart*. LZ: *Landing Zone*. B2B: *Business-to-Business*, miljön för utbyte med externa partner (s. 370).
109. a) *Transaction Hub*, eftersom små organisationer kan använda den effektivt. b) *Registry*, eftersom det kräver minst förändring i många system. c) *Consolidated*, eftersom den passar organisationer med självständiga enheter och olika källsystem (s. 372). Ett bra svar motiverar utifrån antal system, geografisk spridning och styrning.

## Del 12 - Aktiviteter för masterdata och referensdata

110. Drivkrafter: bättre kundservice, effektivare verksamhet och minskade risker kring integritet och regelefterlevnad. Hinder: skillnader i datans betydelse och struktur mellan system. Hindren är kulturella eftersom affärsenheter kan vilja slippa kostnaden för att ändra sina processer, även om förändringen gynnar helheten (s. 371).
111. För att lära sig av processen innan svårare områden tas på. Prioriteringen ska bygga på kostnad och nytta och på hur komplext området är.
112. Det är säkrare att anta att kvaliteten inte är hög. Kvalitetsproblem komplicerar projektet, så bedömningen ska också angripa grundorsakerna.
113. Källorna kan skilja sig i struktur och i hur liknande attribut representeras. Varje system kan vara internt korrekt men använda andra format, koder och definitioner än de andra.
114. Affärsstrategin, plattformarna i befintliga källor, datans härkomst och föränderlighet, krav på fördröjning, antalet källsystem och organisationens storlek och geografiska spridning. Verksamhetsexperter, dataarkitekter och företagsarkitekter bör ge sitt perspektiv (s. 372).
115. När det inte finns något tydligt *System of Record* och flera system levererar data. Datalagret behöver spara historik över ändringar, medan navet kanske bara behöver visa nuläget.
116. MDM är en integrationsprocess och en modell behövs för att få konsekventa resultat och kunna integrera nya källor. En logisk eller kanonisk modell ger organisationsgemensamma definitioner av entiteter och attribut i navet.
117. Analysera poster, ge återkoppling till källsystemen och bidra till att förbättra algoritmerna, alltså åtgärda orsakerna till att poster faller ur processen (s. 372-373).
118. När människor och system börjar använda masterdatan. Med *unidirectional closed loops* menas att värdena flödar i en riktning från masterkällan till systemen, så att alla system hålls konsekventa (s. 373).
119. Effektivare verksamhet och högre datakvalitet. Central hantering är billigare än att flera enheter underhåller egna listor. De viktigaste referensdatamängderna bör styra kraven.
120. En leverantör kan garantera uppdateringar enligt schema och göra grundläggande kvalitetskontroll. Intern referensdata saknar ofta en tydlig källa och ägare, så källorna måste identifieras, jämföras och bedömas och ägarna måste övertygas om nyttan (s. 373).
121. Datans föränderlighet, hur ofta den uppdateras, hur den konsumeras, om historik behövs och hur köpt data levereras. Gränssnittet ska vara enkelt, upprätthålla grundregler som förälder-barn-relationer och låta förvaltare uppdatera utan teknisk hjälp, med arbetsflöden för godkännande och avisering (s. 374).
122. Referensdata är ofta mer än kod och beskrivning. En ZIP-kod har kopplingar till delstat, county och andra geopolitiska attribut. Modeller hjälper konsumenterna att förstå relationerna och kan användas för kvalitetsregler.
123. Förvaltarens namn, ursprungsorganisation, förväntad uppdateringsfrekvens, schema, vilka processer som använder datan och om historiska versioner ska sparas. När användningen är dokumenterad går det att kommunicera ändringar till rätt mottagare (s. 374).
124. Om människor fortsätter med egna listor uppstår samma inkonsekvenser som förut. Policyerna ska styra kvaliteten och kräva att referensdata hämtas från förrådet, direkt eller via ett *System of Reference* (s. 375).

## Del 13 - Verktyg, införande och ändringshantering

125. Integrationsverktyg, verktyg för datatvätt, operativa datalager (ODS), nav för datadelning (DSH) och specialiserade MDM-applikationer. Paketlösningar för produkter, konton och parter och färdiga kvalitetstjänster kan få fart på stora program (s. 375).
126. Det kräver specialiserad verksamhets- och teknikkunskap. Införandet ska ske stegvis genom en serie projekt i en färdplan, prioriterade efter verksamhetens behov och styrda av en övergripande arkitektur.
127. Många problem är inte tekniska utan handlar om definitioner, ansvar och beslut som kräver att människor kommer överens. Utan styrning blir MDM bara ytterligare ett integrationsverktyg.
128. Verksamhetens organisation, antalet *System of Record*, hur datastyrningen är införd, betydelsen av åtkomst och fördröjning och antalet konsumerande system (s. 376).
129. Visa hur data delas och används, visa härkomst, underlätta orsaksanalys, visa hur effektiva integrationsteknikerna är, visa fördröjningen från källa till konsument och avgöra om affärsregler och transformationer är giltiga.
130. Att organisationen är villig att lämna ifrån sig lokal kontroll över delad data. Det kräver kanaler för att ta emot och besvara ändringsförfrågningar och att *Data Governance Council* ser till att det finns policyer och procedurer.
131. Mindre ändringar påverkar några rader, till exempel när Sovjetunionen upplöstes och koden fasades ut medan nya koder lades till. Större revisioner påverkar strukturen: ICD-10 har annat format, andra värden, andra principer och en finare detaljnivå än ICD-9, med cirka 68 000 koder mot 13 000. Övergången krävde systemändringar och nya rapporter (s. 376-377). Läraren kan nämna att WHO:s ICD-11 gäller sedan 2022, medan svensk vård fortfarande använder den svenska versionen ICD-10-SE.
132. Radändringar i extern referensdata, strukturella ändringar i extern referensdata, radändringar i intern referensdata, strukturella ändringar i intern referensdata och nya referensdatamängder (s. 377).
133. Planerade ändringar, som årliga uppdateringar av branschkoder, är kända i förväg och följer ett fast mönster. Oplanerade ändringar kan få oväntade följder och kräver mer bedömning och godkännande.
134. Stegen är: ta emot ändringsbegäran, identifiera intressenter, identifiera påverkan, besluta och kommunicera samt uppdatera och informera. Exempel:

    ```mermaid
    flowchart LR
        A[Ta emot ändringsbegäran] --> B[Identifiera intressenter]
        B --> C[Identifiera påverkan]
        C --> D[Besluta och kommunicera]
        D --> E[Uppdatera och informera]
    ```

    Ett bra svar lägger till ansvar, till exempel att dataförvaltaren tar emot och bedömer, systemförvaltare och användare identifierar påverkan, styrgruppen eller dataägaren beslutar och förvaltaren uppdaterar och informerar.
135. Ett bra svar tar upp att ändringen kommer från en extern källa (SCB), att alla system och rapporter som använder kommunkoder identifieras, att påverkan på historisk statistik och kopplingar bedöms, att beslut tas om hur gamla koder mappas till den nya och när bytet sker och att användarna informeras innan uppdateringen. De gamla koderna bör finnas kvar som utfasade värden för historikens skull.
136. Ett avtal som anger vilken data som får delas och under vilka villkor. Det hjälper när frågor om tillgänglighet eller kvalitet uppstår. Arbetet drivs av datastyrningen och kan involvera dataarkitekter, dataleverantörer, dataförvaltare, applikationsutvecklare, verksamhetsanalytiker, ansvariga för regelefterlevnad och dataskydd samt säkerhetsansvariga (s. 377).
137. De har ett ansvar mot konsumenterna nedströms att leverera data av hög kvalitet, men är beroende av systemen uppströms. Kapitlet nämner SLA (*Service Level Agreements*) och mått på tillgänglighet och kvalitet, processer för att åtgärda grundorsaker och ett standardiserat sätt att kommunicera problem och åtgärder.

## Del 14 - Organisation, kultur, styrning och mått

138. De behöver få sitt arbete gjort och kan uppleva att MDM och RDM gör deras processer krångligare. De flesta förstår ändå att en korrekt och fullständig bild av en kund är bättre än flera ofullständiga (s. 378).
139. Att avgöra vem som ansvarar för vilka beslut (dataförvaltare, arkitekter, chefer och ledning) och vilka beslut som ska fattas gemensamt av förvaltningsteam, styrgrupper och *Data Governance Council*.
140. Vissa inkonsekvenser kräver att människor pratar med varandra och kommer överens om definitioner och regler. Utan styrning blir lösningarna bara ytterligare integrationsverktyg som inte når sin fulla potential.
141. Vilka källor som ska integreras, vilka kvalitetsregler som ska gälla, vilka regler för användningsvillkor som ska följas, vilka aktiviteter som ska övervakas och hur ofta, prioritet och svarsnivåer för förvaltningsarbetet, hur informationen ska presenteras och standardiserade beslutspunkter vid införandet (s. 378).
142. För att organisationens risker ska hanteras genom policyer för integritet, säkerhet och gallring när data delas brett.
143. *Data quality and compliance*: kvalitetspaneler som visar hur väl en entitet eller ett attribut uppfyller kraven, i procent. *Data change activity*: hur snabbt värden ändras, för att förstå källorna och justera algoritmer. *Data ingestion and consumption*: vilka system som levererar och vilka verksamheter som prenumererar. *Service Level Agreements*: hur väl överenskomna nivåer följs. *Data steward coverage*: vem som ansvarar för innehållet och var det saknas ansvar. *Total cost of ownership*: infrastruktur, licenser, personal, konsulter och utbildning. *Data sharing volume and usage*: volym och hastighet på data som definieras, tas in och prenumereras på (s. 379).
144. Ett bra svar har konkreta och mätbara mått, till exempel andelen kundposter med validerad adress, antalet upptäckta dubbletter per månad, andelen matchningar som behövde ändras manuellt, tid från adressändring till uppdatering i alla system och andelen kunddataområden med utsedd dataförvaltare. Varje mått ska ha en källa och ett utgångsvärde.
145. Ett bra svar har bara en A per aktivitet. Exempel: dataförvaltaren är R för att bereda och genomföra ändringen, dataägaren är A, systemförvaltarna är C för att bedöma påverkan, *Data Governance Council* är C eller I beroende på hur stor ändringen är och användarna är I.

## Del 15 - Fördjupning och diskussion

146. Ett bra svar kopplar erfarenheten till begrepp som falska negativa (två kundkonton), brist på ett tydligt *System of Record*, avsaknad av standardisering eller att uppdateringar inte sprids till alla system.
147. Personnummer gör deterministisk matchning mycket enklare och minskar behovet av probabilistiska metoder. Samtidigt finns problem med samordningsnummer, reservnummer och personer utan personnummer. Den gemensamma identifieraren gör det lätt att samköra register, vilket ökar risken för kartläggning och identitetsstöld.
148. Ett bra resonemang skiljer mellan att samla uppgifter för ett tydligt ändamål och att koppla ihop allt som går. GDPR kräver att uppgifter bara används för de ändamål de samlades in för och att inte mer data än nödvändigt behandlas. Kapitel 2 ger stöd för att fråga om individen skulle förvänta sig kopplingen.
149. Ett bra svar konstaterar att olika verksamheter har olika legitima perspektiv på en kund och att data alltid är en ögonblicksbild. Att lova en fullständig sanning kan leda till att fel inte upptäcks och att förtroendet raseras när de väl hittas.
150. Datastyrningen fattar besluten om ansvar, definitioner och regler, masterdata är en av de viktigaste tillämpningarna och datakvaliteten är både förutsättning och resultat. Ett bra svar konstaterar att MDM utan styrning och kvalitetsarbete blir ett tekniskt projekt som inte ger varaktig nytta, vilket kapitlet själv påpekar.
