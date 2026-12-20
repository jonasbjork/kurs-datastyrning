# Instuderingsfrågor: Referensdata och masterdata

> [!NOTE]
> Dessa frågor är framtagna med hjälp av [Claude by Antrophic](https://claude.ai).

De här frågorna är ett stöd för att bearbeta kapitel 10, *Reference and Master Data*, i DAMA-DMBOK. Kapitlet handlar om den data som delas mellan många verksamhetsområden, processer och system: kundregister, produktlistor, landskoder, kontoplaner och liknande. Det förklarar skillnaden mellan referensdata och masterdata, hur samma kund eller produkt kan kännas igen i flera system, hur data kan delas genom olika arkitekturer och varför arbetet inte fungerar utan styrning och förvaltning. Frågorna följer ungefär samma ordning som kapitlet, så det går bra att arbeta med dem avsnitt för avsnitt under läsningen.

Frågorna är av tre slag:

- **Förstå** - förklara ett begrepp eller en modell med egna ord.
- **Tillämpa** - använd kunskapen på ett exempel eller ett påhittat fall.
- **Reflektera** - resonera kring hur det fungerar i en verklig organisation, gärna en du själv känner till.

> [!TIP]
> Försök formulera svaren med egna ord i stället för att översätta boken mening för mening. Den som kan förklara ett begrepp för en kurskamrat utan att titta i boken har förstått det.

> [!IMPORTANT]
> **Om begreppen:** I frågorna används *Reference Data* och referensdata som synonymer, liksom *Master Data* och masterdata. Ibland används ordet grunddata för samma sak i svenska organisationer. Förkortningarna MDM (*Master Data Management*) och RDM (*Reference Data Management*) används som i boken. Begrepp som *System of Record*, *System of Reference*, *Golden Record* och *Trusted Source* används på engelska, eftersom de är etablerade och saknar vedertagna svenska motsvarigheter. *Data steward* och dataförvaltare används som synonymer.
>
> **Om bokens ålder:** Kapitlet skrevs 2017 och många exempel är amerikanska, till exempel delstatskoder, ZIP-koder och NAICS. Några frågor ber om svenska eller europeiska motsvarigheter, så att det går att koppla kapitlet till svenska förhållanden.

## Källor

- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan, kapitel 10 "Reference and Master Data".

## Del 1 - Inledning och drivkrafter

1. **Förstå:** Kapitlet inleds med att viss data behövs i många verksamhetsområden, processer och system. Ge minst fem av kapitlets exempel på sådan data.
2. **Förstå:** Varför utvecklas system och data ofta mer "organiskt" än de som arbetar med *data management* skulle önska? Vilka följder får det för datan?
3. **Förstå:** Kapitlet skriver att människor brukar anta att data är konsekvent i hela organisationen, ända tills de ser motstridig data. Vad menas med det?
4. **Förstå:** Vilka fyra drivkrafter är vanligast när en organisation startar ett program för masterdata? Förklara kort var och en.
5. **Förstå:** Vilka drivkrafter nämner kapitlet för att hantera referensdata centralt?
6. **Förstå:** De flesta datadrivna initiativ fokuserar på transaktionsdata, till exempel ökad försäljning eller lägre kostnader. Varför är de ändå beroende av referens- och masterdata?
7. **Förstå:** Vilka ytterligare fördelar kan arbetet med referens- och masterdata ge, utöver bättre datakvalitet?
8. **Tillämpa:** En yrkeshögskola har elevuppgifter i antagningssystemet, i lärplattformen, i ekonomisystemet och i ett kalkylark hos utbildningsledaren. Beskriv tre konkreta problem som kan uppstå när uppgifterna inte stämmer överens.

## Del 2 - Kontextdiagrammet

9. **Förstå:** Hur definierar kontextdiagrammet (figur 75) arbetet med referens- och masterdata?
10. **Förstå:** Vilka tre mål har arbetet enligt kontextdiagrammet?
11. **Förstå:** Kontextdiagrammet räknar upp aktiviteter för både masterdata och referensdata. Vilka är de och vilken fas (P, C, D eller O) hör var och en till?
12. **Förstå:** Nämn minst fyra indata (*inputs*) och fyra leveranser (*deliverables*) enligt kontextdiagrammet.
13. **Förstå:** Vilka tekniker (*techniques*) och vilka verktyg (*tools*) nämns i kontextdiagrammet?
14. **Förstå:** Vilka mått (*metrics*) föreslår kontextdiagrammet?
15. **Tillämpa:** Kontextdiagrammet skiljer mellan leverantörer (*suppliers*), deltagare (*participants*) och konsumenter (*consumers*). Placera följande i rätt grupp och motivera kort: ämnesexperter, dataförvaltare, datamodellerare, analytiker för masterdata, lösningsarkitekter, dataleverantörer och användare av applikationer. Observera att vissa roller förekommer i mer än en grupp.

## Del 3 - Mål och principer

16. **Förstå:** Vilka tre mål har ett program för referens- och masterdata enligt avsnitt 1.2?
17. **Förstå:** Kapitlet räknar upp sex vägledande principer: *shared data*, *ownership*, *quality*, *stewardship*, *controlled change* och *authority*. Förklara var och en med egna ord.
18. **Förstå:** Vem äger referens- och masterdata enligt principen om ägarskap? Varför kräver den här datan en hög nivå av förvaltning?
19. **Förstå:** Principen om kontrollerad förändring säger att varje identifierare som slås ihop eller delas upp ska gå att återställa. Varför är det viktigt?
20. **Förstå:** Vad säger principen om kontrollerad förändring om ändringar i referensdata?
21. **Förstå:** Varför ska masterdata enligt principen om auktoritet bara kopieras från *System of Record*?
22. **Tillämpa:** Ekonomiavdelningen på ett företag lägger på eget initiativ till en ny kundkategori i sin lista över kundtyper, utan att berätta det för någon. Vilka av de sex principerna bryter det mot och vilka problem kan det leda till?

## Del 4 - Skillnaden mellan masterdata och referensdata

23. **Förstå:** Malcolm Chisholm har föreslagit en taxonomi med sex lager av data. Vilka är de sex lagren?
24. **Förstå:** Enligt Chisholm består masterdata av tre av lagren. Vilka är de? Ge kapitlets exempel på varje.
25. **Förstå:** Hur definierar DAMA:s ordbok masterdata? Vilka exempel ingår i definitionen?
26. **Förstå:** Hur beskriver David Loshin masterdataobjekt?
27. **Förstå:** Vad är den största utmaningen med masterdata enligt kapitlet? Vad kallas den processen också?
28. **Förstå:** På vilka sätt liknar referensdata och masterdata varandra?
29. **Förstå:** På vilka sätt skiljer sig referensdata från masterdata? Ge minst fyra skillnader.
30. **Förstå:** Förklara skillnaden mellan MDM och RDM. Vilket mål har var och en?
31. **Förstå:** Vad menar kapitlet med tvetydiga identifierare (*ambiguous identifiers*)? Vilka två slags tvetydighet nämns?
32. **Förstå:** Varför är ägarskap och ansvar en särskild utmaning för referensdata?
33. **Tillämpa:** Para ihop datatypen med rätt exempel.

    | Datatyp | Exempel |
    |---|---|
    | 1. Referensdata | A. Kontoplanen i ekonomisystemet. |
    | 2. *Enterprise structure data* | B. En kvittorad som visar att en kund köpte två par skor den 3 mars. |
    | 3. *Transaction structure data* | C. Listan över orderstatus: Ny, Pågår, Stängd och Makulerad. |
    | 4. *Transaction activity data* | D. En logg som visar när en order ändrade status och vem som ändrade den. |
    | 5. *Transaction audit data* | E. Kundregistret med kundnummer, namn och adress. |
    | 6. Metadata | F. Beskrivningen av vad kolumnen `kundtyp` betyder och vilka värden den får innehålla. |

## Del 5 - Referensdata och dess struktur

34. **Förstå:** Hur definieras referensdata i avsnitt 1.3.2? Ge exempel på både klassificeringar och extern information.
35. **Förstå:** Kapitlet beskriver tre vanliga sätt att lagra referensdata. Vilka är de?
36. **Förstå:** Vilket metadataattribut lyfter kapitlet fram som särskilt viktigt för referensdata?
37. **Förstå:** Vilka fyra strukturer för referensdata beskriver kapitlet?
38. **Förstå:** Vad består en enkel referenslista av? Vad är skillnaden mellan kod, beskrivning och definition?
39. **Förstå:** I tabell 17 har Storbritannien koden GB och inte UK. Vad vill kapitlet visa med det exemplet?
40. **Förstå:** Varför kan en lista med värden vara både för detaljerad och för grov? Vad rekommenderar kapitlet för att lösa problemet?
41. **Förstå:** Varför behövs definitionerna i tabell 18 för statuskoderna i ett ärendesystem? Varför är de särskilt viktiga när koderna används för mått och analyser?
42. **Förstå:** Vad är en korsreferenslista (*cross-reference list*)? Vad visar exemplet med delstatskoder i tabell 19?
43. **Förstå:** Varför räknas flerspråkiga listor som en sorts korsreferenslista? Varför behöver de enligt kapitlet inte vara normaliserade?
44. **Förstå:** Vad är en taxonomi? Hur kan en taxonomi lagras i en tabell enligt tabell 21 och 22?
45. **Förstå:** Vad är en ontologi och varför räknar vissa organisationer den som referensdata?
46. **Tillämpa:** Gör en enkel referenslista enligt tabell 18 för statusen på en ansökan till en yrkeshögskoleutbildning. Ta med minst fem statusar med kod, beskrivning och definition.
47. **Tillämpa:** Gör en korsreferenslista enligt tabell 19 för tre svenska län. Ta med länsbokstav, länskod och länets namn. Ta reda på vilka koder Statistiska centralbyrån (SCB) använder.
48. **Tillämpa:** Rita en del av en taxonomi som ett Mermaid-diagram, till exempel sortimentet i en matbutik eller utbildningsområdena på en yrkeshögskola. Visa minst tre nivåer.

## Del 6 - Olika slags referensdata

49. **Förstå:** Vad är intern referensdata (*proprietary* eller *internal reference data*)? Vilken avvägning måste dataförvaltarna göra när de hanterar den?
50. **Förstå:** Vad är branschreferensdata (*industry reference data*)? Varför är den en förutsättning för datadelning och samverkan?
51. **Förstå:** Förklara exemplet med ICD (*International Classification of Diseases*). Vad skulle hända om varje läkare och sjukhus skapade sina egna koder?
52. **Förstå:** Vad är geografisk eller geostatistisk referensdata? Ge kapitlets exempel.
53. **Förstå:** Vad är beräkningsreferensdata (*computational reference data*)? Varför köper många organisationer den här typen av data i stället för att underhålla den själva?
54. **Förstå:** Varför behöver referensdata egen metadata? Beskriv kort minst fem av attributen i tabell 23.
55. **Förstå:** Vad är skillnaden mellan en extern, en intern och en *external - extended* dataleverantör enligt tabell 23?
56. **Tillämpa:** Para ihop typen av referensdata med rätt exempel.

    | Typ | Exempel |
    |---|---|
    | 1. Intern referensdata | A. Riksbankens dagliga växelkurser. |
    | 2. Branschreferensdata | B. Befolkningsstatistik per kommun från SCB. |
    | 3. Geografisk referensdata | C. Företagets egen lista över kundsegment. |
    | 4. Beräkningsreferensdata | D. SNI-koder (Svensk näringsgrensindelning) för att klassificera företag efter bransch. |

57. **Tillämpa:** Fyll i metadata enligt tabell 23 för listan över världens länder enligt ISO 3166, som den skulle kunna se ut i en svensk webbutik.

## Del 7 - Masterdata och centrala begrepp

58. **Förstå:** Hur definieras masterdata i avsnitt 1.3.3? Vad är en entitet och vad är en entitetsinstans?
59. **Förstå:** Vilka fyra områden omfattar vanlig masterdata i organisationer?
60. **Förstå:** Förklara skillnaden mellan *System of Record* och *System of Reference*. Ge exempel på båda.
61. **Förstå:** Vad är en *Trusted Source*? Vilka andra namn används för samma sak?
62. **Förstå:** Vad är en *Golden Record*? Varför menar kapitlet att begreppet kan vara missvisande?
63. **Förstå:** Varför föredrar vissa begreppet *Trusted Source* framför *Golden Record*? Använd exemplet om att ekonomi och marknadsföring kan se olika på vad en kund är.
64. **Förstå:** Hur definierar Gartner MDM? Varför betonar kapitlet att MDM är en disciplin och inte ett system?
65. **Förstå:** Vilka sju saker behöver identifieras när en organisation bedömer sina krav på MDM?
66. **Förstå:** Varför är MDM svårt enligt kapitlet? Varför rekommenderas att arbetet tar en datadomän i taget?
67. **Förstå:** Vilka fyra grundläggande steg ingår i planeringen av MDM inom en domän?
68. **Förstå:** MDM beskrivs som en livscykelprocess. Vilka sex aktiviteter är avgörande i livscykeln?
69. **Tillämpa:** En kommun har uppgifter om invånare i socialtjänstens system, skolans system, bygglovssystemet och kundtjänstens ärendesystem. Vilket system borde vara *System of Record* för vilken information? Finns det behov av ett *System of Reference*? Motivera.

## Del 8 - Processteg i MDM

70. **Förstå:** Vilka fem processteg ingår i MDM enligt figur 76?
71. **Tillämpa:** Rita figur 76 som ett Mermaid-diagram.
72. **Förstå:** Vad menas med *system speak*? Hur kan en datamodell hjälpa organisationen att komma förbi det?
73. **Förstå:** Kapitlet skriver att två källsystem kan ha samma attributnamn men värden i helt olika sammanhang. Ge ett eget exempel.
74. **Förstå:** Vilka aktiviteter ingår i datainsamling (*data acquisition*) när en ny datakälla ska föras in i en MDM-lösning?
75. **Förstå:** Förklara de tre förberedande stegen validering, standardisering och berikning. Ge ett exempel på varje.
76. **Tillämpa:** Studera tabell 24 och tabell 25. Vilka förändringar har gjorts i datan och varför gör de det lättare att känna igen samma person?
77. **Tillämpa:** Standardisera följande svenska telefonnummer till ett gemensamt format och motivera formatet: `070-123 45 67`, `0701234567`, `+46 70 123 45 67` och `46701234567`.

## Del 9 - Entitetsupplösning och identitetshantering

78. **Förstå:** Vad är entitetsupplösning (*entity resolution*)? Varför är den avgörande för MDM?
79. **Förstå:** Vad är skillnaden mellan falska positiva (*false positives*) och falska negativa (*false negatives*) vid matchning? Vad blir följden av var och en?
80. **Förstå:** Hur fungerar likhetsanalys (*similarity analysis*)? Vad är ett tröskelvärde?
81. **Förstå:** Förklara skillnaden mellan deterministiska och probabilistiska algoritmer för matchning. Vilka för- och nackdelar har de?
82. **Förstå:** Varför är det viktigt att spara historiken över matchningar?
83. **Förstå:** Beskriv de tre typerna av matchningsregler: *duplicate identification*, *match-link* och *match-merge*.
84. **Förstå:** Varför är *match-merge* mer komplicerat och riskablare än *match-link*?
85. **Förstå:** Vad är ett globalt id (*Global ID*)? Varför ska det bara skapas av en enda godkänd lösning?
86. **Förstå:** Vad innebär hantering av korsreferenser (*X-Ref management*)?
87. **Förstå:** Vad är *affiliation management*? Vad är skillnaden mellan *affiliation relationships* och *parent-child relationships*?
88. **Förstå:** Varför behövs dataförvaltare även när en stor del av MDM-arbetet automatiseras?
89. **Tillämpa:** Studera tabell 26. Förklara varför post 234 och 345 kopplas till samma person medan post 123 räknas som en annan person. Hur säkert är beslutet?
90. **Tillämpa:** Para ihop situationen med rätt begrepp: falsk positiv, falsk negativ, *match-link* eller *match-merge*.
    - a) Två kunder med samma namn och födelsedatum men olika personnummer slås ihop till en kund.
    - b) Samma kund finns två gånger i kundregistret, en gång med gammal och en gång med ny adress. Posterna kopplas aldrig ihop.
    - c) Tre poster från olika system pekar på samma kund via ett gemensamt globalt id, men varje post behåller sina egna uppgifter.
    - d) Tre poster från olika system slås ihop till en enda post där den senaste adressen och det mest kompletta telefonnumret används.
91. **Tillämpa:** Ställ upp egna matchningsregler för att avgöra om två elevposter från olika system gäller samma person. Vilka fält bör ingå? Vilka regler är deterministiska? Vad ska hända när reglerna är osäkra?
92. **Reflektera:** Kapitlet frågar om två poster med samma personnummer, adress och förnamn men olika efternamn gäller samma person. Hur kan ett rimligt resonemang se ut? Vilken risk finns det i att låta kön och ålder påverka bedömningen?

## Del 10 - Domäner för masterdata

93. **Förstå:** Vad är *party master data*? Ge exempel på parter inom handel, offentlig sektor, vård och utbildning.
94. **Förstå:** Vad är målet med CRM (*Customer Relationship Management*)? Varför är identifiering av dubbletter en central del av CRM?
95. **Förstå:** Vilka sex utmaningar finns det med masterdata om parter?
96. **Förstå:** Vad omfattar finansiell masterdata? Vilket system är ofta navet för den?
97. **Förstå:** Vad omfattar juridisk masterdata och vad kan den användas till?
98. **Förstå:** Beskriv kort de olika slags produktmasterdata som kapitlet tar upp: PLM, PDM, produktdata i ERP, i MES och i CRM.
99. **Förstå:** Varför blir gränsen mellan referensdata och masterdata otydlig för platsdata? Hur skiljer kapitlet mellan dem?
100. **Förstå:** Vad är referenskataloger (*reference directories*)? Ge kapitlets exempel.
101. **Förstå:** Kapitlet skriver att fem datakällor kräver tio jämförelsepunkter om de jämförs med varandra men bara fem om de jämförs med en referenskatalog. Förklara uträkningen. Hur många jämförelsepunkter skulle tio källor kräva?
102. **Tillämpa:** Vilka svenska referenskataloger eller registerkällor skulle en organisation kunna använda för att kvalitetssäkra uppgifter om företag och personer? Ge minst två exempel och beskriv vad de innehåller.
103. **Tillämpa:** En anställd på en sportkedja är också kund och medlem i kedjans kundklubb. Beskriv vilka problem det kan ge för masterdata och hur de kan hanteras.

## Del 11 - Arkitektur för datadelning

104. **Förstå:** Vilket system brukar vara *System of Record* för anställda, kunder, ekonomi och produkter enligt kapitlet?
105. **Förstå:** Vad är en *hub-and-spoke*-arkitektur för masterdata? Vilken fördel har den när det gäller integrationspunkter?
106. **Förstå:** Beskriv de tre grundläggande sätten att införa ett nav för masterdata: *Registry*, *Transaction Hub* och *Consolidated*. Vilka för- och nackdelar har var och en?
107. **Tillämpa:** Rita de tre arkitekturerna som Mermaid-diagram. Visa hur källsystemen, navet och de konsumerande systemen hänger ihop och var masterdatan uppdateras.
108. **Förstå:** Förklara förkortningarna i figur 77: MDS, LDS, ODS, DW, DM, LZ och B2B.
109. **Tillämpa:** Vilken av de tre arkitekturerna passar bäst i följande fall? Motivera.
    - a) Ett litet företag med ett affärssystem och en webbutik.
    - b) En global koncern med hundratals system i ett femtiotal länder.
    - c) En organisation med självständiga affärsområden som har egna system men behöver en gemensam bild av kunderna.

## Del 12 - Aktiviteter för masterdata och referensdata

110. **Förstå:** Vilka drivkrafter och hinder för MDM nämner kapitlet? Varför är hindren ofta kulturella?
111. **Förstå:** Varför rekommenderar kapitlet att börja med den enklaste kategorin av masterdata?
112. **Förstå:** Varför ska organisationen aldrig anta att datan har hög kvalitet när källor för masterdata bedöms?
113. **Förstå:** Kapitlet skriver att data kan ha hög kvalitet inom varje källa men ändå inte passa ihop med andra källor. Förklara varför.
114. **Förstå:** Vad påverkar valet av arkitektur för MDM? Vilka roller bör ge sitt perspektiv på valet?
115. **Förstå:** När är en *data sharing hub* särskilt användbar? Vad är skillnaden i historik mellan datalagret och navet?
116. **Förstå:** Varför behöver masterdata modelleras? Vad är en logisk eller kanonisk modell (*canonical model*)?
117. **Förstå:** Vad ska dataförvaltare göra i en MDM-lösning, utöver att hantera poster som inte kunde matchas automatiskt?
118. **Förstå:** När uppstår den verkliga nyttan med masterdata enligt kapitlet? Vad menas med *unidirectional closed loops*?
119. **Förstå:** Vilka är de främsta drivkrafterna för RDM? Vilka referensdatamängder bör styra kraven på ett system för RDM?
120. **Förstå:** Vilka fördelar kan det ha att köpa referensdata från en leverantör? Varför är det ofta svårare att hitta källan till intern referensdata?
121. **Förstå:** Vad behöver tas hänsyn till innan ett verktyg för referensdata köps eller byggs? Vilka krav bör ställas på gränssnittet för manuella uppdateringar?
122. **Förstå:** Varför är det värdefullt att göra datamodeller även för referensdata? Använd exemplet med ZIP-koder.
123. **Förstå:** Vilken metadata är bra att samla in om varje referensdatamängd under förvaltningsprocessen? Varför är det särskilt viktigt att dokumentera vilka processer som använder den?
124. **Förstå:** Varför ger ett centralt förråd av referensdata bara värde om det faktiskt används? Vad behöver policyerna därför kräva?

## Del 13 - Verktyg, införande och ändringshantering

125. **Förstå:** Vilka slags verktyg kan användas för att införa MDM? Vad kan färdiga paketlösningar bidra med?
126. **Förstå:** Varför kan MDM och RDM inte införas över en natt? Hur bör införandet planeras?
127. **Förstå:** Kapitlet skriver att MDM-program misslyckas utan ordentlig styrning. Varför?
128. **Förstå:** Vilka faktorer ska integrationsansatsen ta hänsyn till enligt avsnittet om arkitektur för masterdata?
129. **Förstå:** Varför ska dataflödet övervakas? Nämn minst fyra syften.
130. **Förstå:** Vad är nyckeln till framgångsrik hantering av referensdata enligt avsnitt 4.3?
131. **Förstå:** Förklara skillnaden mellan mindre ändringar och större revisioner av referensdata. Använd kapitlets exempel om Sovjetunionen och om övergången från ICD-9 till ICD-10.
132. **Förstå:** Vilka fem typer av ändringar i referensdata räknar kapitlet upp?
133. **Förstå:** Varför kräver planerade ändringar mindre styrning än oplanerade?
134. **Tillämpa:** Rita processen för ändringsbegäran i figur 78 som ett Mermaid-diagram. Lägg till vem som gör vad i varje steg.
135. **Tillämpa:** En kommunsammanslagning gör att två kommunkoder försvinner och en ny tillkommer. Gå igenom processen i figur 78 och beskriv vad som behöver göras i varje steg.
136. **Förstå:** Vad är ett avtal om datadelning (*data sharing agreement*)? Vad ska det reglera och vilka roller kan behöva delta?
137. **Förstå:** Varför är de som ansvarar för miljön för datadelning beroende av system både uppströms och nedströms? Vilka verktyg nämner kapitlet för att hantera det ansvaret?

## Del 14 - Organisation, kultur, styrning och mått

138. **Förstå:** Varför är det svårt för människor att lämna ifrån sig kontrollen över sin data? Hur kan de som hanterar data lokalt uppfatta ett MDM-projekt?
139. **Förstå:** Vilken kulturförändring beskriver kapitlet som den mest utmanande?
140. **Förstå:** Varför räcker det inte med automatisering för att lösa alla inkonsekvenser i referens- och masterdata? Vad blir lösningarna utan styrning?
141. **Förstå:** Vilka sju saker ska styrningsprocesserna avgöra enligt avsnitt 6?
142. **Förstå:** Varför behöver styrningen föra samman juridik och regelefterlevnad med dem som använder informationen?
143. **Förstå:** Beskriv kort de sju måtten i avsnitt 6.1: *data quality and compliance*, *data change activity*, *data ingestion and consumption*, *Service Level Agreements*, *data steward coverage*, *total cost of ownership* och *data sharing volume and usage*.
144. **Tillämpa:** Föreslå fem konkreta mått för ett MDM-program som hanterar kunddata i en webbutik. Beskriv vad varje mått visar och hur det skulle samlas in.
145. **Tillämpa:** Gör en RACI-matris (*Responsible, Accountable, Consulted, Informed*) för en ändring i en gemensam referensdatamängd, till exempel en ny produktkategori. Ta med rollerna dataförvaltare, dataägare, systemförvaltare, *Data Governance Council* och användare.

## Del 15 - Fördjupning och diskussion

> [!TIP]
> Dessa frågor passar bra att diskutera i grupp.

146. **Reflektera:** Har du själv varit med om att en organisation har haft fel eller olika uppgifter om dig i olika system, till exempel en gammal adress, ett felstavat namn eller två kundkonton? Vad tror du var orsaken och vilka av kapitlets begrepp kan förklara det?
147. **Reflektera:** Sverige har personnummer och organisationsnummer som används i nästan alla register. Hur påverkar det arbetet med entitetsupplösning jämfört med länder utan sådana identifierare? Vilka risker för integriteten finns det med en gemensam identifierare?
148. **Reflektera:** Entitetsupplösning gör det möjligt att koppla ihop uppgifter om samma person från många källor. Var går gränsen mellan bättre datakvalitet och kartläggning av människor? Koppla till dataetiken i kapitel 2 och till GDPR:s principer om ändamålsbegränsning och uppgiftsminimering.
149. **Reflektera:** Kapitlet skriver att en *Golden Record* inte alltid är en sanning. Kan det någonsin finnas en enda sanning om en kund? Vilka risker finns det med att lova användarna att datan är "gyllene"?
150. **Reflektera:** Koppla ihop kapitel 3, 10 och kapitlet om datakvalitet. Hur hänger datastyrning, referens- och masterdata och datakvalitet ihop? Kan en organisation lyckas med masterdata utan de andra två?
