# Instuderingsfrågor: Metadatahantering

> [!NOTE]
> Dessa frågor är framtagna med hjälp av [Claude by Antrophic](https://claude.ai).

De här frågorna är ett stöd för att bearbeta kapitel 12, *Metadata Management*, i DAMA-DMBOK. Kapitlet handlar om den information som beskriver organisationens data: vad datan betyder, var den finns, hur den har skapats, hur den flyttas mellan system och vem som ansvarar för den. Det går igenom olika typer av metadata, var metadata kommer ifrån, hur ett metadataförråd kan byggas upp och hur arbetet styrs och följs upp. Frågorna följer ungefär samma ordning som kapitlet, så det går bra att arbeta med dem avsnitt för avsnitt under läsningen.

Frågorna är av tre slag:

- **Förstå** - förklara ett begrepp eller en modell med egna ord.
- **Tillämpa** - använd kunskapen på ett exempel eller ett påhittat fall.
- **Reflektera** - resonera kring hur det fungerar i en verklig organisation, gärna en du själv känner till.

> [!TIP]
> Försök formulera svaren med egna ord i stället för att översätta boken mening för mening. Den som kan förklara ett begrepp för en kurskamrat utan att titta i boken har förstått det.

> [!IMPORTANT]
> **Om begreppen:** I frågorna används *Metadata* och metadata som synonymer, liksom *Metadata Management* och metadatahantering. *Metadata repository* kallas metadataförråd. *Business glossary* kallas verksamhetsordlista och *data dictionary* kallas dataordbok. *Data lineage* används på engelska eftersom det saknar en vedertagen svensk motsvarighet, men det kan beskrivas som datans härkomst och väg genom systemen. *Data steward* och dataförvaltare används som synonymer.
> 
> **Om bokens ålder:** Kapitlet skrevs 2017. Exemplen om stordata utgår från Hadoop och datasjöar (Data Lakes). Verktygen beskrivs i allmänna termer. I dag talar många organisationer i stället om datakataloger (*data catalogs*), men principerna i kapitlet gäller fortfarande. Några frågor ber om nutida eller svenska motsvarigheter.

## Källor

- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan, kapitel 12 "Metadata Management".

## Del 1 - Inledning och drivkrafter

1. **Förstå:** Kapitlet skriver att den vanligaste definitionen av metadata, "data om data", är missvisande enkel. Vad omfattar metadata enligt kapitlets inledning? Nämn de tre saker som metadata beskriver.
2. **Förstå:** Förklara liknelsen med biblioteket utan kortkatalog. Vad motsvarar böckerna, katalogen och låntagarna i en organisation?
3. **Förstå:** Varför är metadata inte bara en fråga om kunskapshantering utan också om riskhantering?
4. **Förstå:** Kapitlet räknar upp vad en organisation inte vet om den saknar tillförlitlig metadata. Vilka sex saker nämns?
5. **Förstå:** Vad betyder påståendet att en organisation som vill vara datadriven också måste vara metadatadriven?
6. **Förstå:** Avsnitt 1.1 räknar upp tio fördelar med väl hanterad metadata. Välj ut fem och förklara var och en med egna ord.
7. **Förstå:** Vilka fem följder får dåligt hanterad metadata enligt kapitlet?
8. **Förstå:** Varför är metadata avgörande för datastyrning (*data governance*)?
9. **Tillämpa:** En ny analytiker på en kommun ska ta fram statistik över antalet elever i kommunens skolor. Hon hittar tre tabeller som alla heter något med `elev`, men ingen dokumentation. Beskriv vilka problem hon kan råka ut för och vilken metadata som skulle ha hjälpt henne.

## Del 2 - Kontextdiagrammet

10. **Förstå:** Hur definierar kontextdiagrammet (figur 84) metadatahantering?
11. **Förstå:** Vilka fyra mål har metadatahantering enligt kontextdiagrammet?
12. **Förstå:** Kontextdiagrammet räknar upp fem huvudaktiviteter med underaktiviteter. Vilka är de och vilken fas (P, C, D eller O) hör var och en till?
13. **Förstå:** Nämn minst fem indata (*inputs*) och fem leveranser (*deliverables*) enligt kontextdiagrammet.
14. **Förstå:** Vilka tekniker (*techniques*), verktyg (*tools*) och mått (*metrics*) nämns i kontextdiagrammet?
15. **Tillämpa:** Kontextdiagrammet skiljer mellan leverantörer (*suppliers*), deltagare (*participants*) och konsumenter (*consumers*). Placera följande i rätt grupp och motivera kort: databasadministratörer, projektledare, datajournalister, datamodellerare, systemanalytiker, datavetare (*data scientists*), dataförvaltare och verksamhetsanvändare. Observera att dataförvaltare förekommer i mer än en grupp.

## Del 3 - Mål och principer

16. **Förstå:** Vilka fem mål har metadatahantering enligt avsnitt 1.2?
17. **Förstå:** Kapitlet räknar upp åtta vägledande principer: *organizational commitment*, *strategy*, *enterprise perspective*, *socialization*, *access*, *quality*, *audit* och *improvement*. Förklara var och en med egna ord.
18. **Förstå:** Principen om strategi säger att kraven ska vara definierade innan verktyg utvärderas och köps. Varför är det viktigt?
19. **Förstå:** Principen om helhetsperspektiv (*enterprise perspective*) säger både att tänka stort och att leverera stegvis. Hur går de två sakerna ihop?
20. **Förstå:** Vem ska enligt principen om kvalitet hållas ansvarig för kvaliteten på metadata? Varför just den rollen?
21. **Tillämpa:** En organisation köper ett dyrt verktyg för metadata innan den har bestämt vad verktyget ska användas till. Ett år senare används det nästan inte alls. Vilka av de åtta principerna har organisationen inte följt? Vad borde den ha gjort i stället?

## Del 4 - Metadata eller data?

22. **Förstå:** Var går gränsen mellan data och metadata enligt avsnitt 1.3.1? Vad har abstraktionsnivån med saken att göra?
23. **Förstå:** Förklara exemplet med övervakningen av amerikanska telefonsamtal. Varför menar kapitlet att telefonnummer och samtalstider egentligen är vanlig data?
24. **Förstå:** Vad menas med tumregeln att en persons metadata är en annan persons data? Ge kapitlets exempel med en lista över kolumnnamn.
25. **Förstå:** Vad rekommenderar kapitlet att organisationer ska fokusera på i stället för filosofiska gränsdragningar? Vilka fem behov av metadata nämns?
26. **Tillämpa:** En bild som tas med en mobiltelefon innehåller ofta EXIF-data, till exempel tidpunkt, kameramodell och GPS-position. Är det metadata eller data? Resonera utifrån kapitlets tumregel och ge exempel på när svaret kan bli olika.

## Del 5 - Typer av metadata

27. **Förstå:** Vilka tre typer av metadata används vanligen inom IT? Varför rekommenderar kapitlet att typerna ses utifrån var metadatan uppstår och inte hur den används?
28. **Förstå:** Inom biblioteks- och informationsvetenskap används tre andra kategorier: beskrivande (*descriptive*), strukturell (*structural*) och administrativ (*administrative*) metadata. Förklara var och en och ge kapitlets exempel.
29. **Förstå:** Vad fokuserar verksamhetsmetadata (*business metadata*) på? Ge minst sex exempel.
30. **Förstå:** Vad beskriver teknisk metadata (*technical metadata*)? Ge minst sex exempel.
31. **Förstå:** Vad beskriver operativ metadata (*operational metadata*)? Ge minst sex exempel.
32. **Förstå:** Vad står förkortningen CRUD för och varför räknas regler för CRUD som teknisk metadata?
33. **Tillämpa:** Fyll i rätt typ för varje rad i tabellen: verksamhetsmetadata, teknisk metadata eller operativ metadata.

    | Metadata | Typ |
    |---|---|
    | 1. Definitionen av begreppet "aktiv kund". |  |
    | 2. Tabellen `kund` har kolumnen `kund_id` av typen `INTEGER` som primärnyckel. |  |
    | 3. Nattens laddjobb startade 02:00 och avbröts med fel 02:14. |  |
    | 4. Dataförvaltare för kunddata är Lena på marknadsavdelningen. |  |
    | 5. Gruppen `ekonomi_las` har läsbehörighet till tabellen `faktura`. |  |
    | 6. Rapporten över försäljning öppnades 412 gånger förra månaden. |  |
    | 7. Kolumnen `postnummer` ska innehålla fem siffror utan mellanslag. |  |
    | 8. Säkerhetskopior av databasen sparas i 90 dagar. |  |

34. **Tillämpa:** Välj en tabell i ett system du känner till, till exempel ett elevregister eller en webbutik. Beskriv minst tre exempel på verksamhetsmetadata, tre på teknisk metadata och tre på operativ metadata för tabellen.

## Del 6 - Standarder och ostrukturerad data

35. **Förstå:** Vad är ISO/IEC 11179 och vad är syftet med standarden? Vilka delar av standarden räknar kapitlet upp?
36. **Förstå:** Vad räknas som ostrukturerad data enligt avsnitt 1.3.4? Varför är metadata minst lika viktig för ostrukturerad data som för strukturerad?
37. **Förstå:** Kapitlet nämner sex slags metadata för ostrukturerad data: beskrivande, strukturell, administrativ, bibliografisk, arkivmetadata (*record keeping*) och bevarandemetadata (*preservation*). Ge ett exempel på var och en.
38. **Förstå:** Varför måste organisationer som använder datasjöar (*data lakes*) katalogisera datan när den läses in? Vilka attribut nämns som ett minimum?
39. **Tillämpa:** En gymnasieskola ska lägga upp alla sina kursplaner, lektionsfilmer och prov som filer i ett gemensamt arkiv. Föreslå minst sex metadataattribut som varje fil bör ha och förklara vad vart och ett ska användas till.

## Del 7 - Källor till metadata

40. **Förstå:** Varför hanteras metadata ofta dåligt på applikationsnivå enligt avsnitt 1.3.5?
41. **Förstå:** Var uppstår det mesta av den operativa metadatan? Vad är nyckeln till att kunna använda den?
42. **Förstå:** Vilken är den största risken med att bakåtkonstruera (*reverse engineer*) metadata från befintliga system och dokument? Varför är det bättre att ta fram definitioner avsiktligt?
43. **Förstå:** Varför kräver arbetet med verksamhetsmetadata dataförvaltning (*stewardship*)? Vilka färdigheter behövs för att skriva bra definitioner?
44. **Förstå:** Hur kan projektarbete bidra med metadata? Ge kapitlets exempel med datamodellering.
45. **Förstå:** Varför fungerar det sällan att skapa metadata för metadatans egen skull?
46. **Förstå:** Vad är ett metadataförråd (*metadata repository*) enligt avsnitt 1.3.5.1?
47. **Förstå:** Vad är syftet med en verksamhetsordlista (*business glossary*)? Vilka tre målgrupper har den och hur använder var och en den?
48. **Förstå:** Vilka attribut bör en verksamhetsordlista innehålla för varje term? Nämn minst sex.
49. **Förstå:** Varför rekommenderar kapitlet att organisationen inte skriver ut ordlistan? Vilken egenskap är viktigast för en ordlista?
50. **Förstå:** Vad är en CMDB (*Configuration Management Database*) och vad är ett *configuration item* (CI)? Hur hänger CMDB ihop med ändringshantering?
51. **Förstå:** Vad är en dataordbok (*data dictionary*)? Vilken information riskerar att gå förlorad när en logisk modell blir en fysisk databas? Hur kan dataordboken hjälpa?
52. **Förstå:** Vad är skillnaden mellan en dataordbok och en verksamhetsordlista å ena sidan och en katalog (*directory* eller *catalog*) å andra sidan?
53. **Förstå:** Vilken metadata kan integrationsverktyg (*data integration tools*) och verktyg för meddelandehantering (*event messaging tools*) bidra med?
54. **Förstå:** Vilken metadata finns i databasernas systemkataloger (*system catalogs*)?
55. **Förstå:** Vad är ett tjänsteregister (*service registry*)? Nämn minst fem slags metadata som finns i det.
56. **Tillämpa:** Para ihop källan med rätt exempel på metadata.

    | Källa | Exempel |
    |---|---|
    | 1. Verksamhetsordlista | A. Rapporten "Månadsförsäljning" skickas varje måndag till säljcheferna. |
    | 2. BI-verktyg | B. Servern `db01` kör databasen för ekonomisystemet och har ett serviceavtal med en leverantör. |
    | 3. CMDB | C. Definitionen av "bruttomarginal" och vem som har godkänt den. |
    | 4. Dataordbok | D. Kolumnen `orderdatum` är av typen `DATE`, får inte vara tom och har standardvärdet dagens datum. |
    | 5. Verktyg för datakvalitet | E. 3 procent av kundposterna saknar e-postadress. |
    | 6. Tjänsteregister | F. Version 2 av tjänsten `hamta_kund` finns på port 8443 och version 1 är föråldrad. |

57. **Tillämpa:** Tekniska metadata kan ofta hämtas direkt från databasen. I PostgreSQL och flera andra databaser finns schemat `information_schema`. Förklara vad följande fråga returnerar och vilken typ av metadata det är. Prova gärna frågan mot en databas i en Docker-container.

    ```sql
    SELECT table_name, column_name, data_type, is_nullable
    FROM information_schema.columns
    WHERE table_schema = 'public'
    ORDER BY table_name, ordinal_position;
    ```

58. **Tillämpa:** Skriv fem poster i en verksamhetsordlista för en yrkeshögskola, till exempel "elev", "aktiv elev", "avhopp", "kurs" och "examen". Ta med term, definition, synonymer, ansvarig enhet och auktoritativ källa enligt listan i avsnitt 1.3.5.2.

## Del 8 - Arkitektur för metadata

59. **Förstå:** Vilka sex arkitekturlager motsvarar punkter i metadatans livscykel enligt avsnitt 1.3.6?
60. **Förstå:** Beskriv en centraliserad metadataarkitektur. Vilka fördelar och begränsningar har den?
61. **Förstå:** Beskriv en distribuerad metadataarkitektur. Vilka fördelar och begränsningar har den?
62. **Förstå:** Varför är global sökning möjlig i en centraliserad arkitektur men inte i en distribuerad?
63. **Förstå:** Beskriv en hybridarkitektur. Vilka organisationer har störst nytta av den och vilka har mindre nytta?
64. **Förstå:** Vad är en dubbelriktad (*bi-directional*) metadataarkitektur? Vilka utmaningar har den?
65. **Tillämpa:** Rita den centraliserade, den distribuerade och hybridarkitekturen (figur 85-87) som Mermaid-diagram. Visa portalen, metadataförrådet och minst fyra källverktyg. Visa tydligt var metadatan lagras och vart frågorna skickas.
66. **Tillämpa:** Vilken arkitektur passar bäst i följande fall? Motivera.
    - a) En liten organisation med få system och begränsade IT-resurser som vill ha så mycket automatik som möjligt.
    - b) En bank som kräver hög tillgänglighet och en enhetlig bild av metadata, oavsett om källsystemen är i drift.
    - c) En snabbt växande e-handel där den operativa metadatan ändras hela tiden och nya källor tillkommer ofta.

## Del 9 - Strategi, krav och arkitektur

67. **Förstå:** Vad är en metadatastrategi enligt avsnitt 2.1? Vad ska den ge utvecklingsteamen?
68. **Förstå:** Vilka fem steg ingår i arbetet med att ta fram en metadatastrategi? Förklara kort vart och ett.
69. **Förstå:** Varför kommer strategin att förändras över tid?
70. **Förstå:** Vad handlar kraven på metadata först och främst om enligt avsnitt 2.2? Vem ställer kraven?
71. **Förstå:** Kapitlet räknar upp tio funktionella krav: *volatility*, *synchronization*, *history*, *access rights*, *structure*, *integration*, *maintenance*, *management*, *quality* och *security*. Förklara var och en med egna ord.
72. **Förstå:** Kravet på säkerhet säger att viss metadata inte får visas eftersom den avslöjar att mycket skyddad data finns. Ge ett eget exempel på när det kan vara fallet.
73. **Förstå:** Vad ska ett system för metadatahantering klara av enligt avsnitt 2.3? Varför ska slutanvändaren skyddas från de olika källorna?
74. **Förstå:** Vad är en metamodell? Varför är den både ett planeringsverktyg och en källa till metadata i sig?
75. **Förstå:** Studera figur 88. Vilka entiteter finns i exemplet på metamodell och hur är de grupperade i arkitektur, verksamhetsmetadata, logisk data, fysisk data och teknisk metadata?
76. **Tillämpa:** Rita figur 88 som ett ER-diagram i Mermaid. Lägg till rimliga samband mellan entiteterna, till exempel att en term i ordlistan kan kopplas till flera attribut och att ett attribut implementeras som en eller flera kolumner.
77. **Förstå:** Vilka interna och vilka externa metadatastandarder nämns i avsnitt 2.3.2?
78. **Förstå:** Vad innebär det att hantera metadataförråden (*manage metadata stores*)? Ge minst sex exempel på kontrollaktiviteter.
79. **Förstå:** Vilka kvalitetskontroller ingår i hanteringen av metadataförråden enligt avsnitt 2.3.3?
80. **Tillämpa:** En yrkeshögskola vill skapa en enkel verksamhetsordlista och en katalog över sina system. Formulera kraven på metadata utifrån de tio funktionella kraven i avsnitt 2.2. Skriv ett kort krav för vart och ett.

## Del 10 - Skapa, integrera och leverera metadata

81. **Förstå:** Kapitlet skriver att god metadata inte uppstår av en slump. Vad menas med att metadata ska hanteras som en produkt?
82. **Förstå:** Vilka tre allmänna principer för kvalitet i metadata räknar avsnitt 2.4 upp?
83. **Förstå:** Vad innebär integration av metadata? Vilka fyra sätt att hämta metadata från källorna nämns?
84. **Förstå:** Varför kräver integrationen styrning? Vilka slags källor kan ge frågor om kvalitet och betydelse?
85. **Förstå:** Förklara skillnaden mellan ett proprietärt (*proprietary*) och ett semiproprietärt (*semi-proprietary*) gränssnitt för skanning av metadata. Varför beskrivs det semiproprietära som en mer öppen arkitektur?
86. **Förstå:** Vilka fyra typer av filer används och skapas vid skanning? Vad används var och en till?
87. **Förstå:** Vad är ett mellanlagringsområde (*staging area*) för metadata och vad är det bra för?
88. **Förstå:** Vilka sätt att leverera metadata till konsumenterna räknar avsnitt 2.4.2 upp? Nämn minst fem.
89. **Förstå:** I vilka format utbyts metadata med externa organisationer?
90. **Förstå:** Till vad används metadata enligt avsnitt 2.5? Varför kan verksamhetsanvändare och tekniska användare behöva olika gränssnitt?
91. **Tillämpa:** Rita metadatans väg från källorna till användarna som ett Mermaid-diagram: skanning, mellanlagring, laddning till förrådet och leverans via till exempel en webbportal, rapporter och ett API.

## Del 11 - Verktyg och tekniker

92. **Förstå:** Vilket är det viktigaste verktyget för att hantera metadata? Vad brukar det innehålla?
93. **Förstå:** Varför kan verktyg för metadatahantering själva vara en källa till metadata?
94. **Förstå:** Vad är *data lineage* och vad är konsekvensanalys (*impact analysis*)? Hur hänger de ihop?
95. **Förstå:** Förklara skillnaden mellan *As Implemented Lineage* och *As Designed Lineage*.
96. **Förstå:** Vad menas med *stitching*? Varför behövs det?
97. **Förstå:** Studera figur 89. Vilka dataelement beror *Total Backorder* på och hur heter de fysiskt? Vilken verksamhetsmetadata visas i figuren?
98. **Förstå:** Vad är skillnaden mellan *lineage* på dataelementnivå och *lineage* på systemnivå (figur 90)? Varför behövs båda?
99. **Förstå:** Beskriv de två strategierna för att hitta *lineage*: med verksamhetsfokus och med tekniskt fokus. Var börjar var och en och vilka frågor kan den besvara?
100. **Förstå:** Vad händer i organisationen när *lineage* inte är dokumenterad?
101. **Förstå:** Varför ska metadata märkas (*tagging*) redan när data läses in i en datasjö? Ge exempel på vilka märkningar som kan läggas till.
102. **Tillämpa:** Rita *lineage* för nyckeltalet "genomströmning" på en yrkeshögskola, det vill säga andelen elever som tar examen, som ett Mermaid-diagram. Utgå från källsystemen för antagning och betyg, visa transformationerna och sluta i en rapport till ledningen.
103. **Tillämpa:** Kolumnen `personnummer` i ett elevregister ska ändras från tio till tolv tecken. Beskriv hur en konsekvensanalys kan gå till och vilken metadata som behövs för att göra den.

## Del 12 - Införande och förändring

104. **Förstå:** Varför ska en hanterad metadatamiljö införas stegvis? Vilken roll har ett pilotprojekt?
105. **Förstå:** Varför rekommenderar kapitlet en öppen relationsdatabas för metadataförrådet? Varför ska innehållet vara generiskt och inte spegla källsystemens databaser?
106. **Förstå:** Vilka tre risker med att sakna metadata av hög kvalitet ska bedömas enligt avsnitt 5.1?
107. **Förstå:** Vad ska en formell bedömning av organisationens mognad för metadata omfatta? Vad kan resultatet användas till?
108. **Förstå:** Varför möter metadatainitiativ ofta kulturellt motstånd?
109. **Förstå:** Kapitlet ger exempel på metadata som kräver samordning, till exempel strukturen på anställningsnummer och fordonsidentifieringsnummer. Varför är just den sortens metadata ett bra argument för att börja?
110. **Tillämpa:** Det är bara två personer på en organisation som verkligen förstår hur datan i ekonomisystemet hänger ihop. Den ena ska gå i pension om ett halvår. Föreslå ett konkret arbetssätt för att fånga deras kunskap som metadata innan det är för sent.

## Del 13 - Styrning och mått

111. **Förstå:** Varför rekommenderar kapitlet att formella roller och ansvar för metadata tilldelas? Vad menas med att metadatastyrningen själv är beroende av metadata?
112. **Förstå:** Vilket ansvar har teamet för datastyrning enligt avsnitt 6.1?
113. **Förstå:** Vilka statusar kan en verksamhetsterm gå igenom i en mogen metadatastyrning?
114. **Tillämpa:** Rita livscykeln för en verksamhetsterm som ett tillståndsdiagram (`stateDiagram`) i Mermaid. Ta med kandidat, godkänd, publicerad, ersatt och avvecklad samt vem som fattar beslut vid varje övergång.
115. **Förstå:** Varför behöver metadatastrategin integreras i systemutvecklingens livscykel (SDLC, *Systems Development Life Cycle*)?
116. **Förstå:** Vad ska en huvudkatalog (*master catalog*) över metadatalösningar innehålla? Nämn minst sex saker.
117. **Förstå:** Varför är metadatastandarder viktiga i utbytet med partner, kunder, leverantörer och myndigheter? När i planeringen bör branschstandarder väljas?
118. **Förstå:** Vad är XML, JSON, DTD och XSD? Varför krävs det ofta egen utveckling för att integrera olika verktyg trots att de stöder XML?
119. **Förstå:** Vad ska riktlinjer för metadata innehålla? Förklara regeln att en term inte får definieras med hjälp av termen själv.
120. **Förstå:** Varför är det svårt att mäta nyttan av metadata? Vad föreslår kapitlet att mäta redan i riskbedömningen?
121. **Förstå:** Beskriv kort de åtta måtten i avsnitt 6.4: *repository completeness*, *management maturity*, *steward representation*, *usage*, *business glossary activity*, *master data service data compliance*, *documentation quality* och *repository availability*.
122. **Tillämpa:** Skriv om följande definitioner så att de följer riktlinjerna i avsnitt 6.3 och förklara vad som var fel:
    - a) *Aktiv elev:* En elev som är aktiv.
    - b) *Kund:* Se tabellen `kund`.
    - c) *Intäkt:* Pengar.
123. **Tillämpa:** Föreslå fem konkreta mått för en verksamhetsordlista i en kommun. Beskriv vad varje mått visar och hur det skulle samlas in.
124. **Tillämpa:** Gör en RACI-matris (*Responsible, Accountable, Consulted, Informed*) för processen att lägga till en ny term i verksamhetsordlistan. Ta med rollerna dataförvaltare, dataägare, metadataspecialist, *Data Governance Council* och användare.

## Del 14 - Fördjupning och diskussion

> [!TIP]
> Dessa frågor passar bra att diskutera i grupp.

125. **Reflektera:** Har du själv varit med om att två personer eller avdelningar har menat olika saker med samma ord, till exempel "kund", "anställd" eller "försäljning"? Vilka följder fick det och hur hade en verksamhetsordlista kunnat hjälpa?
126. **Reflektera:** Kapitlets fotnot hänvisar till en artikel med titeln "We kill people based on metadata". Vad säger det om hur mycket metadata kan avslöja om människor? Koppla till dataetiken i kapitel 2 och till GDPR.
127. **Reflektera:** GDPR kräver i artikel 30 att personuppgiftsansvariga för ett register över behandlingar av personuppgifter. På vilket sätt är det registret metadata? Vad skulle en organisation utan metadatahantering ha svårt att svara på vid en granskning från Integritetsskyddsmyndigheten (IMY)?
128. **Reflektera:** Svenska myndigheter delar data med varandra och med allmänheten, till exempel på dataportal.se. Vilken roll spelar metadata och gemensamma standarder för att andra ska kunna hitta och förstå datan?
129. **Reflektera:** I dag finns både öppen källkod och kommersiella verktyg för datakataloger. Ta reda på vad minst ett sådant verktyg kan göra och jämför med de funktioner som kapitlet beskriver. Vad är nytt och vad är sig likt sedan 2017?
130. **Reflektera:** Kapitlet påstår att metadatahantering har låg prioritet i många organisationer. Varför tror du att det är så? Hur skulle du argumentera för metadata inför en ledningsgrupp som bara vill se konkret affärsnytta?
131. **Reflektera:** Koppla ihop kapitel 3, 10, 12 och kapitlet om datakvalitet. Hur hänger datastyrning, referens- och masterdata, metadata och datakvalitet ihop? Kan en organisation lyckas med något av dem utan metadata?

