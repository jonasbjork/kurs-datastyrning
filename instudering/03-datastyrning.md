# Instuderingsfrågor: Datastyrning

> [!NOTE]
> Dessa frågor är framtagna med hjälp av [Claude by Antrophic](https://claude.ai).
 
De här frågorna är ett stöd för att bearbeta kapitel 3, *Data Governance*, i DAMA-DMBOK. Kapitlet handlar om hur en organisation utövar beslutanderätt och kontroll över sina datatillgångar. Det beskriver varför datastyrning behövs, hur styrningen kan organiseras, vilka roller som ingår, hur policyer och standarder tas fram och hur arbetet kan införas och hållas vid liv över tid. Frågorna följer ungefär samma ordning som kapitlet, så det går bra att arbeta med dem avsnitt för avsnitt under läsningen.

Frågorna är av tre slag:

- **Förstå** - förklara ett begrepp eller en modell med egna ord.
- **Tillämpa** - använd kunskapen på ett exempel eller ett påhittat fall.
- **Reflektera** - resonera kring hur det fungerar i en verklig organisation, gärna en du själv känner till.

> [!TIP]
> Försök formulera svaren med egna ord i stället för att översätta boken mening för mening. Den som kan förklara ett begrepp för en kurskamrat utan att titta i boken har förstått det.

> [!IMPORTANT]
> **Om begreppen:** Kapitlet använder många engelska termer. I frågorna används *data governance* och datastyrning som synonymer, liksom *data steward* och dataförvaltare. *Business glossary* kallas här verksamhetsordlista.

## Källor

- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan, kapitel 3 "Data Governance".

## Del 1 - Vad är datastyrning?

1. **Förstå:** Hur definierar kapitlet datastyrning (*Data Governance*, DG)? Vilka tre delar ingår i begreppet kontroll enligt definitionen?
2. **Förstå:** Kapitlet påstår att alla organisationer fattar beslut om data, oavsett om de har en formell datastyrning eller inte. Vad är då skillnaden när en organisation inför ett formellt program för datastyrning?
3. **Förstå:** Vad är syftet med datastyrning? Hur skiljer sig fokus för datastyrning från fokus för *data management* i stort?
4. **Förstå:** Kapitlet räknar upp åtta områden som de flesta program för datastyrning omfattar. Nämn minst sex av dem och beskriv kort vad tre av dem innebär.
5. **Förstå:** Vilka tre saker gör ett program för datastyrning för att nå sina mål?
6. **Förstå:** Vilka två slags stöd kräver de flesta organisationer för att kunna införa formell datastyrning? Ge exempel på chefsroller som kan vara sponsorer.
7. **Förstå:** Varför måste datastyrning innehålla en komponent för kulturförändring? Vilken grundtanke inom förändringsledning lyfter kapitlet fram?
8. **Reflektera:** Kapitlet skriver att kultur kan få vilken strategi som helst att spåra ur. Ge ett exempel från en arbetsplats, skola eller förening där en ny regel eller ett nytt system inte fick genomslag. Vad berodde det på?

## Del 2 - Kontextdiagrammet för datastyrning

9. **Förstå:** Vilka tre mål har datastyrning enligt kontextdiagrammet?
10. **Förstå:** Kontextdiagrammet delar in aktiviteterna i fyra huvudgrupper. Vilka är de och vilken fas (P, D, C eller O) hör var och en till?
11. **Förstå:** Nämn minst sex indata (*inputs*) till arbetet med datastyrning.
12. **Förstå:** Nämn minst åtta leveranser (*deliverables*) från arbetet med datastyrning.
13. **Förstå:** Vilka fyra slags mått (*metrics*) föreslår kontextdiagrammet?
14. **Förstå:** Vilka tekniker och verktyg nämns i kontextdiagrammet? Vad säger de om vad datastyrning främst handlar om?
15. **Tillämpa:** Kontextdiagrammet skiljer mellan leverantörer (*suppliers*), deltagare (*participants*) och konsumenter (*consumers*). Placera följande i rätt grupp: tillsynsmyndigheter, styrgrupper, projektledare, ämnesexperter, CIO (*Chief Information Officer*) och partnerorganisationer. Motivera kort.

## Del 3 - Drivkrafter

16. **Förstå:** Vilken är oftast den vanligaste drivkraften för datastyrning enligt kapitlet? I vilka branscher är den särskilt stark? Vilken ytterligare drivkraft har tillkommit?
17. **Förstå:** Beskriv det typiska scenariot där ett företag "backar in" i datastyrning via *Master Data Management* (MDM).
18. **Förstå:** Kapitlet delar in drivkrafterna i två huvudgrupper. Vilka är de? Nämn alla underområden i respektive grupp.
19. **Förstå:** Varför är det viktigt att drivkrafterna kopplas till organisationens övergripande affärsstrategi? Vad händer om fokus i stället hamnar på att bygga upp en "DG-organisation"?
20. **Förstå:** Kapitlet jämför datastyrning med revision och redovisning. Förklara liknelsen.
21. **Förstå:** Vad är skillnaden mellan datastyrning och IT-styrning (*IT governance*)? Vad är COBIT och hur stor del av ramverket handlar om data?
22. **Tillämpa:** Para ihop drivkraften med rätt situation.

    | Drivkraft | Situation |
    |---|---|
    | 1. *Data security* | A. Ett företag lägger sin kunddatabas i en molntjänst och behöver reglera i avtalet vem som får göra vad med datan. |
    | 2. *Privacy* | B. Utvecklingsprojekt bygger om samma kundregister gång på gång eftersom ingen har koll på vilka register som redan finns. |
    | 3. *Data quality improvement* | C. En vårdgivare behöver kontrollera att patientuppgifter bara används för de ändamål som policyn tillåter. |
    | 4. *Efficiency in development projects* | D. Säljrapporter visar olika siffror beroende på vilket system de hämtas från, så ledningen litar inte på dem. |
    | 5. *Vendor management* | E. En bank behöver säkerställa att data är tillgänglig, oförändrad och går att granska i efterhand. |

## Del 4 - Mål och principer

23. **Förstå:** Vilket är det övergripande målet med datastyrning?
24. **Förstå:** Ett program för datastyrning ska vara *sustainable*, *embedded* och *measured*. Förklara vad var och en innebär med egna ord.
25. **Förstå:** Varför beskrivs datastyrning som något som inte är ett projekt? Vad bygger hållbar datastyrning på?
26. **Förstå:** Beskriv de sex principerna från *The Data Governance Institute*: *Leadership and strategy*, *Business-driven*, *Shared responsibility*, *Multi-layered*, *Framework-based* och *Principle-based*.
27. **Förstå:** Kapitlet skriver att datastyrning är ett verksamhetsprogram och inte ett IT-program. Vad innebär det för vilka beslut datastyrningen ska styra?
28. **Förstå:** Varför är det bättre att formulera principer innan policyer skrivs, enligt kapitlet? Hur kan principer hjälpa mot motstånd?

## Del 5 - Styrning, förvaltning och den datacentrerade organisationen

29. **Förstå:** Kapitlet jämför datastyrning med en revisor som kontrollerar ekonomiska processer utan att själv sköta ekonomin. Vad innebär det att datastyrning bygger på en åtskillnad mellan tillsyn (*oversight*) och utförande (*execution*)?
30. **Tillämpa:** Rita sambandet mellan datastyrning och *data management* som ett Mermaid-diagram, ungefär som figur 15 i kapitlet. Ta med tillsyn, utförande och datans livscykel.
31. **Förstå:** Vad kännetecknar en datacentrerad organisation (*data-centric organization*)? Hur ser den på data jämfört med en organisation som behandlar data som en biprodukt?
32. **Förstå:** Varför är det ett problem att många blandar ihop data och informationsteknik? Vilka hinder i den befintliga kulturen nämner kapitlet?
33. **Förstå:** Vilka fyra principer delar ofta de organisationer som vill få ut mer värde av sina data?

## Del 6 - Organisationen för datastyrning

34. **Förstå:** Kapitlet jämför datastyrning med politisk styrning. Vilka tre slags funktioner finns och vad motsvarar de inom datastyrning?
35. **Förstå:** Varför väljer de flesta organisationer en representativ form av datastyrning?
36. **Förstå:** På vilka sätt kan olika styrmodeller skilja sig åt? Varför ska en organisation vara beredd att förändra sin modell över tid?
37. **Förstå:** Figur 16 delar in datastyrningen i en "*Legislative & Judicial View*" och en "*Executive View*". Vad betyder "*Do the right things*" respektive "*Do things right*"? Varför betonar kapitlet att figuren inte är ett organisationsschema?
38. **Förstå:** Beskriv de fem typiska organen i tabell 4: *Data Governance Steering Committee*, *Data Governance Council* (DGC), *Data Governance Office* (DGO), *Data Stewardship Teams* och *Local Data Governance Committee*.
39. **Förstå:** Vilket av organen har högst beslutanderätt och vilket ansvar har det för finansieringen?
40. **Förstå:** Vad varnar kapitlet mindre organisationer för när det gäller lokala styrkommittéer?
41. **Förstå:** Förklara de tre operativa modellerna *centralized*, *replicated* och *federated*.
42. **Tillämpa:** Vilken operativ modell skulle passa bäst i följande organisationer? Motivera.
    - a) Ett lokalt företag med 40 anställda och ett gemensamt affärssystem.
    - b) En koncern med tre helt fristående dotterbolag i olika branscher som ändå vill arbeta på samma sätt med data.
    - c) En region med sjukhus, vårdcentraler och kollektivtrafik som behöver gemensamma definitioner av till exempel invånare och adress men har olika verksamheter.

## Del 7 - Dataförvaltare och dataförvaltarskap

43. **Förstå:** Vad menas med dataförvaltarskap (*data stewardship*)? Vilka andra benämningar används ibland för den som utför liknande uppgifter?
44. **Förstå:** Vad avgör vilket fokus arbetet med dataförvaltarskap får i en viss organisation?
45. **Förstå:** Kapitlet nämner fyra områden som arbetet med dataförvaltarskap oftast fokuserar på. Vilka är de och vad innebär vart och ett?
46. **Förstå:** Hur definierar kapitlet ordet *steward*? Vems intressen ska en dataförvaltare företräda?
47. **Tillämpa:** Para ihop typen av dataförvaltare med rätt beskrivning.

    | Typ | Beskrivning |
    |---|---|
    | 1. *Chief Data Steward* | A. En databasadministratör som ansvarar för den tekniska sidan av en viss datamängd. |
    | 2. *Executive Data Steward* | B. Leder och företräder team av affärs- och tekniska dataförvaltare i diskussioner med andra team och ledningen. |
    | 3. *Enterprise Data Steward* | C. En ämnesexpert i verksamheten som ansvarar för en delmängd av datan och definierar den tillsammans med intressenter. |
    | 4. *Business Data Steward* | D. Kan leda styrorganen i stället för CDO eller fungera som CDO i en virtuell organisation. |
    | 5. *Data Owner* | E. En affärsdataförvaltare som har rätt att fatta och godkänna beslut om data inom sin domän. |
    | 6. *Technical Data Steward* | F. En chef på hög nivå som sitter i *Data Governance Council*. |
    | 7. *Coordinating Data Steward* | G. Har tillsyn över en datadomän tvärs över flera verksamhetsfunktioner. |

48. **Förstå:** Första upplagan av DMBOK skrev att "de bästa dataförvaltarna hittas, de skapas inte". Vad menas med det? Hur nyanserar den andra upplagan påståendet?
49. **Reflektera:** Tänk på en arbetsplats eller verksamhet du känner till. Finns det någon som redan fungerar som en informell dataförvaltare, till exempel den som alla frågar när siffrorna inte stämmer? Vad skulle det innebära för den personen om rollen formaliserades?

## Del 8 - Datapolicyer och värdering av data

50. **Förstå:** Vad är en datapolicy enligt kapitlet? Vilka delar av datans hantering styr policyer?
51. **Förstå:** Vad är skillnaden mellan policyer, standarder och procedurer när det gäller "vad" och "hur"? Hur många policyer bör en organisation ha och hur bör de formuleras?
52. **Förstå:** Vad är värdering av datatillgångar (*data asset valuation*)? Varför är det svårt att koppla data till ekonomiskt värde?
53. **Förstå:** Vad betyder det att data är *non-fungible*? Varför kan det ge en konkurrensfördel?
54. **Förstå:** När uppstår värde av data enligt kapitlet? Vilka kostnader ska vägas mot nyttan?
55. **Förstå:** Beskriv de fem andra sätten att mäta värde som kapitlet nämner: *replacement cost*, *market value*, *identified opportunities*, *selling data* och *risk cost*.
56. **Förstå:** Vilka tre slags juridiska eller regulatoriska risker ligger till grund för en värdering baserad på riskkostnad (*risk cost*)?
57. **Förstå:** Tabell 5 översätter redovisningsprinciper (*Generally Accepted Accounting Principles*) till informationsprinciper. Nämn minst sex av de tio principerna och förklara kort vad tre av dem innebär.
58. **Tillämpa:** Para ihop principen från tabell 5 med rätt situation.
    - a) En e-handlare upptäcker att produktdatan kan innehålla fel och kontrollerar saken innan den rapporteras vidare.
    - b) Kunddatabasen granskas varje år av en extern part.
    - c) Ett företag får vite efter att ha behållit personuppgifter som skulle ha raderats.
    - d) Ledningen utser en namngiven person som ytterst ansvarar för all personaldata.
    - e) Datan behandlas som en del av kärnverksamheten och inte som något tillfälligt som uppstår i förbifarten.

    Principerna är: *Accountability Principle*, *Audit Principle*, *Due Diligence Principle*, *Going Concern Principle* och *Liability Principle*.

## Del 9 - Att definiera datastyrning i organisationen

59. **Förstå:** Vad måste vara tydligt för att datastyrning ska lyckas, enligt avsnittet om att definiera datastyrning för organisationen? Varför behöver organisationen ofta definiera vad "*enterprise*" betyder?
60. **Förstå:** Varför är bedömningar av nuläget (*readiness assessments*) viktiga både innan och efter att ett program har startat?
61. **Förstå:** Beskriv de fyra typiska bedömningarna: *data management maturity*, *capacity to change*, *collaborative readiness* och *business alignment*.
62. **Förstå:** Varför varnar kapitlet för att anta att en organisation kan samarbeta? Vad har det med dataförvaltarskap att göra?
63. **Förstå:** Vad gör aktiviteten *Discovery and Business Alignment*? Vilken roll har en analys av datakvaliteten i den?
64. **Förstå:** Vad är syftet med att identifiera så kallade *power users* under kartläggningen?
65. **Förstå:** Vilka organisatoriska kontaktytor (*touch points*) ska CDO (*Chief Data Officer*) utveckla enligt kapitlet? Beskriv minst tre av dem.
66. **Förstå:** Vilka fyra leveranser ingår i en strategi för datastyrning? Vad innehåller en *charter*?
67. **Förstå:** Vilka fyra faktorer ska vägas in när en organisation bygger sin operativa modell (*operating framework*)?
68. **Tillämpa:** Jämför två organisationer: en bank och en mindre tillverkare av möbler. Hur påverkar faktorerna i fråga 67 vilken slags datastyrning de behöver?

## Del 10 - Policyer, dataprojekt och förändringsledning

69. **Förstå:** Beskriv processen för hur mål, principer och policyer tas fram, granskas och antas. Vilka aktörer är inblandade i vilket steg?
70. **Förstå:** Kapitlet ger flera exempel på hur policyer kan se ut. Nämn minst tre. Vad måste hända med policyerna efter att de har antagits?
71. **Tillämpa:** Formulera tre korta datapolicyer för en yrkeshögskola som hanterar elevdata, till exempel närvaro, betyg och kontaktuppgifter. Håll dem korta och tydliga, så som kapitlet rekommenderar.
72. **Förstå:** Varför kan projekt för att förbättra *data management* vara svåra att få gehör för? Hur bör de "säljas in"?
73. **Förstå:** Vilken roll har DGC i projekt för att förbättra *data management*? Vilka krav på data ska fångas tidigt i SDLC (*Software Development Life Cycle*)?
74. **Förstå:** Vad är organisatorisk förändringsledning (*Organizational Change Management*, OCM)? Vad kännetecknar en organisation som är mogen i hur den hanterar förändring?
75. **Förstå:** Vilka fem ansvarsområden ska teamet för förändringsledning ha enligt kapitlet?
76. **Förstå:** Vad ska kommunikationen i ett förändringsprogram för datastyrning fokusera på?
77. **Förstå:** Kapitlet hänvisar till fem nyckelområden för att mäta effekten av förändringsledning (de brukar kallas ADKAR-modellen). Vilka är de?
78. **Förstå:** Varför behöver belöningar och nyckeltal (*KPI*) för de anställda förändras när datastyrning införs?

## Del 11 - Ärendehantering och regelefterlevnad

79. **Förstå:** Vad är ärendehantering (*issue management*) inom datastyrning? Nämn minst sex av de typer av ärenden som kapitlet räknar upp.
80. **Förstå:** Beskriv eskaleringsvägen för dataärenden i figur 20. Hur stor andel av konflikterna löses på respektive nivå?
81. **Tillämpa:** Rita eskaleringsvägen som ett Mermaid-diagram, från *Data Stewardship Teams* upp till *Data Governance Steering Committee*. Ange andelen ärenden på varje nivå och vad som händer med ärenden som inte kan lösas av DGC.
82. **Förstå:** Vilka kontrollmekanismer och procedurer kräver ärendehanteringen?
83. **Förstå:** Varför är ärendehantering så viktig för förtroendet för datastyrningen?
84. **Förstå:** Vilken roll har datastyrningen när det gäller regelefterlevnad (*regulatory compliance*)? Nämn minst tre av de regelverk som kapitlet tar upp och vilka branscher de gäller.
85. **Förstå:** Vilka frågor måste en organisation besvara för att bedöma vad ett regelverk innebär för den?
86. **Tillämpa:** Välj GDPR från kapitel 2 och besvara kapitlets frågor om regelefterlevnad för en tänkt webbutik. Ta med minst fem av frågorna.

## Del 12 - Att genomföra och förankra datastyrning

87. **Förstå:** Varför går det inte att införa datastyrning över en natt? Vad bör en färdplan (*implementation roadmap*) visa?
88. **Förstå:** Vilka fyra aktiviteter prioriteras tidigt i införandet?
89. **Förstå:** Hur definieras en standard i kapitlet? Vilka fördelar ger standarder?
90. **Förstå:** Varför varierar standarder ofta så mycket inom och mellan organisationer? Vad säger kapitlet om huruvida standarder för datastyrning ska vara frivilliga?
91. **Förstå:** Vem skriver datastandarder och vem granskar och antar dem? Varför är det värt att dokumentera standarder från början?
92. **Förstå:** Vad är en procedur inom *data management*? Vad har procedurer och standarder gemensamt?
93. **Tillämpa:** Kapitlet ger exempel på vad som kan standardiseras inom varje kunskapsområde. Välj tre kunskapsområden och ge ett eget konkret exempel på en standard för vart och ett.
94. **Förstå:** Varför behövs en verksamhetsordlista (*business glossary*)? Vilka fyra mål har den?
95. **Förstå:** Vilka krav ställer kapitlet på definitionerna i en verksamhetsordlista? Vilken annan metadata kopplas till varje term?
96. **Tillämpa:** Skriv en post i en verksamhetsordlista för begreppet "aktiv kund" i en webbutik. Ta med definition, undantag, synonymer, ansvarig dataförvaltare och minst en affärsregel.
97. **Förstå:** Hur samarbetar datastyrningen med arkitekturgrupperna? Vem tar fram och vem antar företagets datamodell (*enterprise data model*)?
98. **Förstå:** Hur betraktar dagens redovisning data? Hur kan en organisation börja uppskatta värdet av data med hjälp av informationsgap (*information gaps*)?
99. **Förstå:** Vad innebär det att förankra (*embed*) datastyrning? Vad innehåller en driftsplan (*operations plan*) och vad krävs för att datastyrningen ska vara hållbar?
100. **Förstå:** Vad är en *Data Governance Community of Interest* och när är den särskilt användbar?

## Del 13 - Verktyg, införande och mått

101. **Förstå:** Kapitlet skriver att datastyrning i grunden handlar om organisatoriskt beteende och inte kan lösas med teknik. Varför behövs ändå verktyg? Vad bör en organisation göra innan den väljer ett verktyg?
102. **Förstå:** Vad bör en webbplats för programmet för datastyrning innehålla? Nämn minst sex saker.
103. **Förstå:** Beskriv kort de fyra övriga verktygen: verksamhetsordlista, arbetsflödesverktyg, dokumenthanteringsverktyg och *Data Governance Scorecards*.
104. **Förstå:** Hur rullas datastyrning oftast ut enligt kapitlet? Varför införs den sällan i hela organisationen på en gång?
105. **Förstå:** Hur definierar kapitlet hållbarhet (*sustainability*)? Varför kan en strategi för datastyrning misslyckas om kulturen ignoreras?
106. **Förstå:** Vilka fyra verktyg behövs för att justera och kommunicera förändringar under införandet? Varför får färdplanen inte vara stel?
107. **Förstå:** Varför är mått särskilt viktiga för datastyrning? Beskriv måtten inom de tre områdena *value*, *effectiveness* och *sustainability*.
108. **Tillämpa:** Föreslå fem konkreta mått för ett program för datastyrning på en kommun, minst ett inom vart och ett av de tre områdena i fråga 107. Beskriv hur varje mått skulle samlas in.

## Del 14 - Fördjupning och diskussion

> [!TIP]
> Dessa frågor passar bra att diskutera i grupp.

109. **Reflektera:** Kapitlet beskriver datastyrning som "styrning", men många upplever ordet som byråkratiskt. Hur skulle du förklara nyttan med datastyrning för en chef som tycker att det bara låter som mer administration?
110. **Reflektera:** Kapitlet skrevs 2017. Sedan dess har AI, molntjänster och nya regelverk som EU:s AI-förordning och NIS2 förändrat hur organisationer arbetar med data. Vilka nya drivkrafter för datastyrning ser du i dag?
111. **Reflektera:** Ett vanligt råd är att börja med datastyrning i ett avgränsat område i stället för i hela organisationen. Vilka för- och nackdelar har det?
112. **Reflektera:** Dataförvaltare ska ha en del av sin arbetstid avsatt för uppdraget. Vad händer om rollen bara läggs ovanpå ett befintligt heltidsjobb?
113. **Reflektera:** Koppla ihop kapitel 2 och kapitel 3. Hur kan datastyrning bidra till att en organisation hanterar data etiskt och inte bara lagligt?
