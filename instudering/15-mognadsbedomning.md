# Instuderingsfrågor: Mognadsbedömning av data management

> [!NOTE]
> Dessa frågor är framtagna med hjälp av [Claude by Antrophic](https://claude.ai).

De här frågorna är ett stöd för att bearbeta kapitel 15, *Data Management Maturity Assessment*, i DAMA-DMBOK. Kapitlet handlar om hur en organisation kan ta reda på hur väl den faktiskt hanterar sin data i dag och hur den kan planera förbättringar. Det förklarar vad en mognadsmodell är, vilka nivåer som brukar finnas, hur en bedömning planeras och genomförs, hur resultatet tolkas och omsätts i en färdplan och varför bedömningen behöver upprepas. Frågorna följer ungefär samma ordning som kapitlet, så det går bra att arbeta med dem avsnitt för avsnitt under läsningen.

Frågorna är av tre slag:

- **Förstå** - förklara ett begrepp eller en modell med egna ord.
- **Tillämpa** - använd kunskapen på ett exempel eller ett påhittat fall.
- **Reflektera** - resonera kring hur det fungerar i en verklig organisation, gärna en du själv känner till.

> [!TIP]
> Försök formulera svaren med egna ord i stället för att översätta boken mening för mening. Den som kan förklara ett begrepp för en kurskamrat utan att titta i boken har förstått det.

> [!IMPORTANT]
> **Om begreppen:** I frågorna används *Data Management Maturity Assessment* och mognadsbedömning som synonymer. Förkortningen DMMA används som i boken. *Capability Maturity Model* (CMM) kallas ibland mognadsmodell och *framework* kallas ramverk. Kapitlet använder ibland förkortningen DMM för själva mognadsmodellen, till exempel i *DMM framework*. Begrepp som *baseline*, *roadmap* och *executive briefing* används på engelska första gången och förklaras med svenska ord: utgångsläge, färdplan och ledningsgenomgång.
> 
> **Om bokens ålder:** Kapitlet skrevs 2017. Flera av de ramverk som beskrivs har uppdaterats eller bytt ägare sedan dess, till exempel har CMMI Institute blivit en del av ISACA och EDM Council har släppt nya versioner av DCAM. Några frågor ber därför om att kontrollera hur ramverken ser ut i dag.

## Källor

- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan, kapitel 15 "Data Management Maturity Assessment".

## Del 1 - Inledning och mognadsmodeller

1. **Förstå:** Vad är en *Capability Maturity Assessment* (CMA) och vad är en *Capability Maturity Model* (CMM)? Hur hänger de två begreppen ihop?
2. **Förstå:** Var kommer idén om mognadsmodeller ifrån? Vilken organisation tog fram den första modellen och vad var syftet från början?
3. **Förstå:** Kapitlet räknar upp sex vanliga nivåer, från nivå 0 till nivå 5. Vilka är de och vad kännetecknar var och en i korthet?
4. **Förstå:** Kapitlet skriver att ingen nivå kan hoppas över. Varför är det så? Vad händer med processerna för varje ny nivå?
5. **Förstå:** Vilka tre saker kan en organisation rikta in sin färdplan på efter en mognadsbedömning?
6. **Förstå:** En DMMA kan omfatta olika mycket av organisationen. Vilka tre omfattningar nämner kapitlet?
7. **Förstå:** Kapitlet skriver att en DMMA kan överbrygga klyftan mellan verksamhetens och IT:s syn på data management. Hur kan en gemensam mognadsmodell bidra till det?
8. **Förstå:** Varför krävs det en viss mognad redan innan en organisation kan genomföra en mognadsbedömning?
9. **Tillämpa:** Tänk på en vardaglig färdighet, till exempel att laga mat eller att sköta sin privatekonomi. Beskriv hur nivåerna 1 till 5 skulle kunna se ut för den färdigheten.

## Del 2 - Drivkrafter

10. **Förstå:** Kapitlet räknar upp sex skäl till att organisationer genomför mognadsbedömningar. Vilka är de? Förklara kort var och en.
11. **Förstå:** I exemplet om organisatorisk beredskap vill organisationen börja arbeta med masterdata. Hur kan en DMMA hjälpa till innan ett MDM-program startar? Koppla gärna till kapitel 10.
12. **Tillämpa:** Ett energibolag ska gå samman med ett mindre bolag i samma bransch. Vilka av drivkrafterna gäller i den situationen? Vad skulle bolaget vilja få reda på genom en mognadsbedömning?
13. **Tillämpa:** Ge ett exempel på ett svenskt eller europeiskt regelverk som ställer krav på hur en organisation hanterar data. På vilket sätt skulle det regelverket kunna vara en drivkraft för en mognadsbedömning?

## Del 3 - Kontextdiagrammet

14. **Förstå:** Hur definierar kontextdiagrammet (figur 103) en mognadsbedömning av data management?
15. **Förstå:** Vilka tre mål har en DMMA enligt kontextdiagrammet?
16. **Förstå:** Kontextdiagrammet räknar upp fem huvudaktiviteter. Vilka är de och vilken fas (P, C, D eller O) hör var och en till?
17. **Förstå:** Nämn minst fyra indata (*inputs*) och sex leveranser (*deliverables*) enligt kontextdiagrammet.
18. **Förstå:** Vilka tekniker (*techniques*) och vilka verktyg (*tools*) nämns i kontextdiagrammet?
19. **Förstå:** Vilka mått (*metrics*) föreslår kontextdiagrammet?
20. **Tillämpa:** Kontextdiagrammet skiljer mellan leverantörer (*suppliers*), deltagare (*participants*) och konsumenter (*consumers*). Placera följande i rätt grupp och motivera kort: ledningen, dataförvaltare, tillsynsmyndigheter, revision, bedömare (*maturity assessors*), ämnesexperter och medarbetare. Observera att vissa roller förekommer i mer än en grupp.
21. **Reflektera:** Varför kan tillsynsmyndigheter och revision räknas som konsumenter av resultatet från en mognadsbedömning?

## Del 4 - Mål och principer

22. **Förstå:** Vilket är det primära målet med en mognadsbedömning enligt avsnitt 1.2?
23. **Förstå:** Kapitlet skriver att en DMMA kan ha en positiv inverkan på kulturen. Vilka fem saker bidrar den till?
24. **Förstå:** Varför utvecklas program för data management ofta i silor? Hur kan en DMMA hjälpa organisationen att få en sammanhållen bild?
25. **Tillämpa:** En kommun har tre förvaltningar som var och en har byggt upp sitt eget sätt att hantera data. Beskriv hur en gemensam mognadsbedömning skulle kunna påverka samarbetet mellan förvaltningarna, både positivt och negativt.

## Del 5 - Mognadsnivåer och deras kännetecken

26. **Förstå:** Kapitlet skriver att mycket få organisationer befinner sig på nivå 0. Varför finns nivån ändå med i modellen?
27. **Förstå:** Beskriv nivå 1, *Initial / Ad Hoc*. Vad säger kapitlet om verktyg, styrning, roller, kontroller och datakvalitet på den nivån?
28. **Förstå:** Vad är det som förändras när en organisation når nivå 2, *Repeatable*? Vilka bedömningskriterier kan användas för att visa att nivån är nådd?
29. **Förstå:** Vad kännetecknar nivå 3, *Defined*? Varför blir resultaten av processerna mer förutsägbara på den nivån?
30. **Förstå:** Vad kännetecknar nivå 4, *Managed*? Vad menas med att organisationen börjar hantera risker kopplade till data?
31. **Förstå:** Vad kännetecknar nivå 5, *Optimization*? Vad innebär det att spridningen av data är kontrollerad?
32. **Förstå:** På vilken nivå börjar begreppen masterdata och referensdata att uppmärksammas enligt kapitlet? Vad säger det om sambandet mellan mognad och MDM?
33. **Tillämpa:** Läs beskrivningarna nedan och avgör vilken mognadsnivå varje organisation troligen befinner sig på. Motivera svaret med kännetecken från kapitlet.
    - Ett företag har en enda person som vet hur kundregistret hänger ihop. När hon är på semester kan ingen ta fram korrekta rapporter.
    - En region har fastställda policyer för datahantering, gemensamma datamodeller och centrala processer som används i alla verksamheter.
    - En bank mäter datakvaliteten löpande, gör revisioner av dataflöden från början till slut och har en central funktion för planering och styrning.
    - En skola har börjat använda ett gemensamt verktyg för elevdata och har skrivit in ansvar för data i några befattningsbeskrivningar.
34. **Tillämpa:** Rita mognadsmodellen i figur 104 som ett Mermaid-diagram, till exempel som ett flödesschema från vänster till höger, med två eller tre kännetecken för varje nivå.

## Del 6 - Bedömningskriterier och visualisering

35. **Förstå:** Kapitlet använder datamodellering som exempel på hur bedömningskriterierna kan skilja sig mellan nivåerna. Vad frågar bedömningen efter på var och en av nivåerna 1 till 5?
36. **Förstå:** Inom varje nivå kan kriterierna bedömas på en skala. Vilken skala ges som exempel och vad visar den?
37. **Förstå:** Kriterier kan formuleras utifrån kategorierna i kontextdiagrammet. Vilka fyra kategorier nämns och vilka frågor kan ställas inom var och en?
38. **Förstå:** Beskriv diagrammet i figur 105. Vad visar den yttre och den inre ringen och var finns de största riskerna?
39. **Tillämpa:** Formulera tre bedömningskriterier för datasäkerhet (kapitel 7), ett för var och en av kategorierna *activity*, *tools* och *people and resources*. Ange vad som skulle krävas för att kriteriet ska få betyget 4 - *Effective*.
40. **Tillämpa:** En organisation har bedömt sin nuvarande och önskade nivå inom fem kunskapsområden. Data Governance: nuvarande 1, önskad 3. Datakvalitet: nuvarande 2, önskad 4. Metadata: nuvarande 1, önskad 2. Datasäkerhet: nuvarande 3, önskad 4. Referens- och masterdata: nuvarande 1, önskad 3. Vilka områden bör prioriteras enligt logiken i figur 105? Finns det skäl att prioritera annorlunda?
41. **Tillämpa:** Ta fram ett spindeldiagram (radardiagram) som liknar figur 105 med värdena från föregående fråga. Använd valfritt verktyg, till exempel ett kalkylark eller ett Pythonskript med `matplotlib`.

## Del 7 - Befintliga ramverk för mognadsbedömning

42. **Förstå:** Kapitlet skriver att de flesta ramverk kan kopplas till DAMA-DMBOK:s kunskapsområden, men att de skiljer sig åt i fokus och innehåll. Vad bör en organisation göra innan den väljer ett ramverk?
43. **Förstå:** Vilka sex områden bedöms i CMMI:s *Data Management Maturity Model* (DMM)? Vilket exempel ges på delprocesser inom datakvalitet?
44. **Förstå:** Vem står bakom DCAM (*Data Management Capability Assessment Model*) och vilken bransch är modellen främst framtagen för? Vad fokuserar poängsättningen på?
45. **Förstå:** IBM Data Governance Council Maturity Model är organiserad kring fyra kategorier. Vilka är de och vad ingår i var och en?
46. **Förstå:** Vad skiljer Stanfords mognadsmodell för datastyrning från de andra modellerna? Vilka grundläggande komponenter och projektkomponenter skiljer modellen mellan?
47. **Förstå:** Vilka kriterier används i Gartners mognadsmodell för *Enterprise Information Management* (EIM)?
48. **Tillämpa:** Gör en tabell som jämför de fem ramverken. Ta med vem som står bakom ramverket, vilket fokus det har och om det är allmänt eller branschspecifikt.
49. **Tillämpa:** Ta reda på hur ett av ramverken ser ut i dag, till exempel DCAM eller CMMI. Har det fått en ny version, ny ägare eller nya områden sedan boken skrevs? Ange källan.

## Del 8 - Planera bedömningen

50. **Förstå:** Kapitlet skriver att syftet med en bedömning är att synliggöra styrkor och förbättringsmöjligheter, inte att lösa problem. Varför är det en viktig avgränsning?
51. **Förstå:** Varifrån kan bevisen i en bedömning komma? Ge kapitlets exempel.
52. **Förstå:** Kapitlet varnar för att korta ner eller redigera en modell för mycket. Vad kan hända då?
53. **Förstå:** Varför måste målen för bedömningen vara tydliga för ledningen och verksamheterna? Vad styr målen när det gäller val av modell, prioriterade områden och deltagare?
54. **Förstå:** Vad bör en organisation tänka på när den väljer ramverk enligt avsnitt 2.1.2? Vilken kompetens behöver teamet som genomför bedömningen ha?
55. **Förstå:** Jämför en lokal bedömning (*localized assessment*) med en bedömning av hela organisationen (*enterprise assessment*). Vilka för- och nackdelar har var och en?
56. **Förstå:** Vilka metoder för informationsinsamling nämns i avsnitt 2.1.4? Varför är det viktigt att bedömningen går snabbt?
57. **Förstå:** Varför är kommunikationen så viktig vid en mognadsbedömning? Vilka fyra saker ska kommuniceras till intressenterna innan bedömningen börjar?
58. **Förstå:** Vilka risker för motstånd eller oro ska organisationen bedöma innan den börjar, enligt avsnitt 2.1.5?
59. **Tillämpa:** En yrkeshögskola vill göra sin första mognadsbedömning. Föreslå en lämplig avgränsning för en första bedömning och motivera valet utifrån kapitlets resonemang om lokala bedömningar.
60. **Tillämpa:** Skriv ett kort informationsmejl till medarbetarna på yrkeshögskolan i föregående fråga. Mejlet ska ta upp de fyra punkter som kapitlet säger att kommunikationen ska beskriva.

## Del 9 - Genomföra bedömningen och tolka resultatet

61. **Förstå:** Vilken information samlas in i steget *Gather Information*? Nämn minst åtta exempel.
62. **Förstå:** Varför behövs diskussion och avstämning när deltagarna har betygsatt kriterierna? Varför är det viktigt att nå en gemensam bild av nuläget?
63. **Förstå:** Beskriv de fem stegen i förfiningen av betygen i avsnitt 2.2.2.
64. **Förstå:** Vad innebär det att tolka resultatet enligt avsnitt 2.3? Vad påverkar hur lång tid det tar att nå målnivån?
65. **Förstå:** Hur bör resultatet presenteras för att få betydelse för organisationen? Vad ska kopplas ihop?
66. **Förstå:** Vilka tio delar bör en bedömningsrapport innehålla enligt avsnitt 2.3.1?
67. **Förstå:** Vad är en ledningsgenomgång (*executive briefing*) och hur skiljer den sig från bedömningsrapporten?
68. **Förstå:** Kapitlet skriver att ledningen ofta vill sikta högre än rekommendationerna. Vad innebär det och vad måste då tas med i analysen?
69. **Tillämpa:** Två avdelningschefer har gett olika betyg på samma kriterium. Den ena säger att det finns en fungerande process för att logga datakvalitetsproblem, den andra säger att processen bara finns på papper. Beskriv hur bedömningsteamet bör gå till väga för att komma fram till ett slutligt betyg.

## Del 10 - Förbättringsprogram och ny bedömning

70. **Förstå:** Vilka delar av organisationen bör en DMMA ha direkt påverkan på enligt avsnitt 2.4? Hur ska rekommendationerna vara utformade?
71. **Förstå:** Hur kan ett betyg från en bedömning omvandlas till ett löpande mått? Förklara med hjälp av kapitlets exempel med nivå "n" och förmåga "z".
72. **Förstå:** Varför måste nya projekt påverkas för att förbättringarna ska få genomslag?
73. **Förstå:** Vilka fyra delar ska färdplanen (*roadmap*) innehålla?
74. **Förstå:** Vilka fem steg ingår i cykeln för ständig förbättring enligt avsnitt 2.5?
75. **Förstå:** Ge minst tre skäl till att göra om bedömningen med jämna mellanrum.
76. **Tillämpa:** Rita hela livscykeln för en DMMA som ett Mermaid-diagram, från planering till ny bedömning. Markera var resultatet går tillbaka in i nästa varv.
77. **Tillämpa:** Använd resultatet i fråga 40 och skriv en enkel färdplan för två år med de fyra delar som kapitlet kräver.

## Del 11 - Verktyg och tekniker

78. **Förstå:** Vilka fyra verktyg beskrivs i avsnitt 3? Vilket är det viktigaste?
79. **Förstå:** Varför kan avsaknaden av förråd för kunskap och metadata vara ett tecken på låg mognad? Varför är det inte alltid uppenbart för deltagarna att det finns ett metadataförråd?
80. **Förstå:** Kapitlet räknar upp tolv kriterier att ta hänsyn till när ett ramverk väljs. Välj ut sex av dem och förklara dem med egna ord.
81. **Förstå:** Vad innebär det att ett ramverk är *non-prescriptive*? Varför är det en fördel?
82. **Förstå:** Varför bör ett ramverk vara leverantörsneutralt och teknikneutralt?
83. **Förstå:** Hur kan DAMA-DMBOK användas vid en mognadsbedömning, trots att boken inte är uppbyggd som en mognadsmodell? Vilka fördelar nämner kapitlet?
84. **Tillämpa:** Använd fem av kriterierna i avsnitt 4.1 och jämför två av ramverken från del 7. Vilket skulle passa bäst för en svensk kommun? Motivera.

## Del 12 - Risker och kulturförändring

85. **Förstå:** Varför är det bra att göra en bedömning av beredskap och risker innan själva mognadsbedömningen?
86. **Förstå:** Tabell 33 räknar upp typiska risker vid en DMMA. Välj ut fem av riskerna och beskriv vilka åtgärder kapitlet föreslår för var och en.
87. **Förstå:** Vad menas med att det saknas "*Data Speak*" i en organisation? Hur kan det hanteras?
88. **Förstå:** Hur föreslår kapitlet att underlag som är ofullständiga eller inaktuella ska hanteras i betygsättningen?
89. **Förstå:** Vad är det första steget i en organisatorisk och kulturell förändring enligt avsnitt 5.2? Hur kan en DMMA bidra till förändringen?
90. **Tillämpa:** Ledningen på ett medelstort företag tycker att en mognadsbedömning är "ännu en konsultrapport som ingen läser". Använd tabell 33 och föreslå hur bedömningsteamet kan skapa stöd för arbetet.

## Del 13 - Styrning och mått

91. **Förstå:** Vilka delar ingår i livscykeln för en DMMA enligt avsnitt 6?
92. **Förstå:** Vem har ansvaret för att övervaka DMMA-processen? Vem tar över ansvaret om det inte finns någon formell datastyrning?
93. **Förstå:** Vem bör vara sponsor för processen och varför?
94. **Förstå:** Kapitlet skriver att mått inte bara är en del av förbättringsarbetet utan också ett viktigt verktyg för kommunikation. Vad menas med det?
95. **Förstå:** Beskriv kort de sex exempel på mått som nämns i avsnitt 6.2: *DMMA ratings*, *resource utilization rates*, *risk exposure*, *spend management*, *inputs to the DMMA* och *rate of change*.
96. **Förstå:** Förklara kapitlets exempel på *risk exposure*, där en organisation på nivå 1 vill starta en ny verksamhet som kräver hög automatisering.
97. **Tillämpa:** Formulera ett mått av samma slag som kapitlets exempel "Every resource in the organization spends 10% of their time manually aggregating data" för en verksamhet du känner till. Beskriv hur måttet skulle kunna samlas in.
98. **Tillämpa:** Föreslå fem konkreta mått för att följa upp en färdplan efter en mognadsbedömning. Ange för varje mått vad det visar, hur det samlas in och hur ofta det bör följas upp.

## Del 14 - Fördjupning och diskussion

> [!TIP]
> Dessa frågor passar bra att diskutera i grupp.

99. **Reflektera:** Tänk på en organisation du har arbetat i eller känner till, till exempel en arbetsplats, en förening eller en skola. Vilken mognadsnivå tror du att den har när det gäller hantering av data? Vilka tecken pekar åt det hållet?
100. **Reflektera:** Är det alltid ett mål att nå nivå 5? Resonera kring när en lägre nivå kan vara rimlig och hur kostnaden för att nå en högre nivå ska vägas mot nyttan.
101. **Reflektera:** En mognadsbedömning bygger till stor del på intervjuer och självskattning. Vilka risker finns det med att deltagarna betygsätter sin egen verksamhet? Hur kan bedömningen göras mer tillförlitlig?
102. **Reflektera:** Kapitlet skriver att resultatet kan påverka människors arbete. Hur kan en mognadsbedömning upplevas av en medarbetare vars arbetssätt får låga betyg? Vad krävs för att bedömningen ska upplevas som ett stöd och inte som en kontroll?
103. **Reflektera:** Mognadsmodeller används även inom andra områden, till exempel informationssäkerhet och projektledning. Vilka styrkor och svagheter har idén att mäta mognad i nivåer?
104. **Reflektera:** Koppla ihop kapitel 3, 15 och kapitlet om datakvalitet. Hur kan en mognadsbedömning användas som en del av datastyrningen och hur kan resultatet användas för att prioritera arbetet med datakvalitet?
