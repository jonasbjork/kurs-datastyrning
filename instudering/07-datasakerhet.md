# Instuderingsfrågor: Datasäkerhet

> [!NOTE]
> Dessa frågor är framtagna med hjälp av [Claude by Antrophic](https://claude.ai).

De här frågorna är ett stöd för att bearbeta kapitel 7, *Data Security*, i DAMA-DMBOK. Kapitlet handlar om hur en organisation skyddar sina datatillgångar: hur behörig åtkomst möjliggörs och obehörig åtkomst förhindras, hur data klassificeras efter känslighet och regelverk, vilka hot och risker som finns och hur policyer, standarder, kontroller och revision hänger ihop. Frågorna följer ungefär samma ordning som kapitlet, så det går bra att arbeta med dem avsnitt för avsnitt under läsningen.

Frågorna är av tre slag:

- **Förstå** - förklara ett begrepp eller en modell med egna ord.
- **Tillämpa** - använd kunskapen på ett exempel eller ett påhittat fall.
- **Reflektera** - resonera kring hur det fungerar i en verklig organisation, gärna en du själv känner till.

> [!TIP]
> Försök formulera svaren med egna ord i stället för att översätta boken mening för mening. Den som kan förklara ett begrepp för en kurskamrat utan att titta i boken har förstått det.

> [!IMPORTANT]
> **Om begreppen:** Kapitlet använder många engelska termer. I frågorna används *data security* och datasäkerhet som synonymer, liksom *data steward* och dataförvaltare. *Least privilege* används på engelska, eftersom det är det etablerade begreppet. *Entitlement* översätts inte heller, eftersom kapitlet ger ordet en särskild betydelse.
>
> **Om bokens ålder:** Kapitlet skrevs 2017. Vissa exempel och råd har hunnit bli inaktuella, till exempel om lösenordsbyten och vissa hashalgoritmer. Några frågor tar upp detta särskilt, så att det går att resonera kring vad som har förändrats.

## Källor

- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan, kapitel 7 "Data Security".

## Del 1 - Vad är datasäkerhet?

1. **Förstå:** Hur definierar kapitlet datasäkerhet? Vilka fyra saker ska säkerhetspolicyer och procedurer ge stöd för enligt definitionen?
2. **Förstå:** Kapitlet konstaterar att detaljerna i datasäkerhet skiljer sig mellan branscher och länder, men att målet är detsamma. Vilket är det gemensamma målet?
3. **Förstå:** Kapitlet räknar upp fem källor till krav på datasäkerhet: intressenter, myndighetskrav (*government regulations*), affärsmässiga egenintressen (*proprietary business concerns*), legitima behov av åtkomst och avtalsförpliktelser. Beskriv kort vad var och en innebär.
4. **Förstå:** Varför är legitima behov av åtkomst en källa till krav på datasäkerhet? Vad händer om den sidan glöms bort?
5. **Förstå:** Figur 62 nämner *Goldilocks principle*. Vad innebär den när det gäller datasäkerhet?
6. **Tillämpa:** En vårdcentral ska bygga ett nytt journalsystem. Ge ett konkret exempel på krav från var och en av de fem källorna i fråga 3.

## Del 2 - Kontextdiagrammet för datasäkerhet

7. **Förstå:** Vilka tre mål har datasäkerhet enligt kontextdiagrammet (figur 63)?
8. **Förstå:** Kontextdiagrammet nämner fem aktiviteter. Vilka är de och vilken fas (P, C, D eller O) hör var och en till?
9. **Förstå:** Nämn minst fyra indata (*inputs*) och minst sex leveranser (*deliverables*) från arbetet med datasäkerhet.
10. **Förstå:** Vilka fem slags mått (*metrics*) föreslår kontextdiagrammet?
11. **Tillämpa:** Kontextdiagrammet skiljer mellan leverantörer (*suppliers*), deltagare (*participants*) och konsumenter (*consumers*). Placera följande i rätt grupp och motivera kort: dataförvaltare, tillsynsmyndigheter, verksamhetens användare, företagsarkitekter, internrevisorer, externa revisorer och informationssäkerhetsteamet.

## Del 3 - Drivkrafter

12. **Förstå:** Vilka två drivkrafter är de viktigaste för arbetet med datasäkerhet enligt kapitlet? Hur kan de stödja varandra?
13. **Förstå:** Vilka slags risker är kopplade till datasäkerhet enligt avsnittet om drivkrafter?
14. **Förstå:** Varför bör datasäkerhet hanteras som en gemensam satsning för hela organisationen? Vad händer annars?
15. **Förstå:** Informationssäkerhet börjar med att klassificera data. Beskriv de fyra stegen i processen.
16. **Förstå:** Varför innebär det en hög risk att samla stora mängder känslig data på ett enda ställe?
17. **Förstå:** Kapitlet skiljer mellan externa hot och interna risker. Ge exempel på båda. Vilken orsak till dataförluster lyfter kapitlet särskilt fram?
18. **Förstå:** Hur kan god informationssäkerhet bidra till affärstillväxt?
19. **Förstå:** Vad menar kapitlet med att säkerhet kan vara en tillgång (*security as an asset*)? Vilken roll har metadata?

## Del 4 - Mål och principer

20. **Förstå:** Kapitlet räknar upp sex vägledande principer för datasäkerhet: *collaboration*, *enterprise approach*, *proactive management*, *clear accountability*, *metadata-driven* och *reduce risk by reducing exposure*. Förklara var och en med egna ord.
21. **Förstå:** Vilka parter ska samarbeta kring datasäkerhet enligt principen om samarbete?
22. **Förstå:** Vad menas med *chain of custody* för data?
23. **Tillämpa:** Principen *reduce risk by reducing exposure* säger att spridningen av känslig data ska minimeras, särskilt till miljöer som inte är produktion. Ge tre exempel på hur känslig data kan hamna i test- eller utvecklingsmiljöer och föreslå hur det kan undvikas.

## Del 5 - Sårbarhet, hot och risk

24. **Förstå:** Vad är en sårbarhet (*vulnerability*)? Ge minst tre av kapitlets exempel.
25. **Förstå:** Varför är miljöer som inte är produktion ofta mer sårbara än produktionsmiljöer? Vilken slutsats drar kapitlet?
26. **Förstå:** Vad är ett hot (*threat*)? Varför betonar kapitlet att hot inte alltid är avsiktliga?
27. **Förstå:** Vad betyder risk enligt kapitlet? Vilka faktorer används för att beräkna risken för ett visst hot?
28. **Förstå:** Hur kan risker prioriteras? Vem ska delta i prioriteringen?
29. **Tillämpa:** Para ihop begreppet med rätt exempel.

    | Begrepp | Exempel |
    |---|---|
    | 1. Sårbarhet | A. Sannolikheten att kunddatabasen läcker under året och vad det skulle kosta i böter och förlorat förtroende. |
    | 2. Hot | B. En server som inte har fått säkerhetsuppdateringar på åtta månader. |
    | 3. Risk | C. Ett e-postmeddelande med en bifogad fil som innehåller virus. |

30. **Förstå:** Vad beskriver en riskklassificering? Förklara de tre exempelnivåerna *Critical Risk Data* (CRD), *High Risk Data* (HRD) och *Moderate Risk Data* (MRD).
31. **Förstå:** Kapitlet skriver att den högsta säkerhetsklassningen för någon enskild uppgift i en *entitlement* avgör klassningen för hela sammanställningen. Förklara vad det innebär.
32. **Förstå:** Hur kan ansvaret för informationssäkerhet vara organiserat beroende på organisationens storlek? Vad är en CISO (*Chief Information Security Officer*)?
33. **Förstå:** Varför går samarbetet mellan IT och *data management* ofta förlorat enligt kapitlet? Vad behöver de för att samarbeta bättre?
34. **Förstå:** Vilket är det första steget i NIST:s ramverk för riskhantering (*NIST Risk Management Framework*)? Varför är en företagsövergripande datamodell viktig för det steget?

## Del 6 - Säkerhetsprocesser och övervakning

35. **Förstå:** Vilka är de fyra A:na (*the four A's*)? Vilket E har lagts till och varför?
36. **Förstå:** Förklara skillnaden mellan *authentication* och *authorization*.
37. **Förstå:** Ordet *access* används både som verb och som substantiv i kapitlet. Vad betyder det i de två fallen?
38. **Förstå:** Vad är en *entitlement*? Varför behövs en inventering av all data som exponeras genom varje *entitlement*?
39. **Förstå:** Vad krävs för att en formell revision ska räknas som giltig?
40. **Tillämpa:** Para ihop situationen med rätt process bland de fyra A:na och E.
    - a) En användare loggar in med lösenord och en kod från sin mobil.
    - b) En chef beslutar att en ny ekonomiassistent ska få se leverantörsreskontran men inte lönedata.
    - c) Säkerhetsavdelningen går varje kvartal igenom loggar över vem som har läst patientjournaler.
    - d) En nyanställd kan börja arbeta i affärssystemet redan första dagen.
    - e) En förteckning visar exakt vilka tabeller och kolumner som rollen "Kundtjänst" ger tillgång till.
41. **Förstå:** Vad är skillnaden mellan aktiv och passiv övervakning (*active* och *passive monitoring*)? Vilken av dem är en upptäcktsmekanism och vilken är en bedömningsmekanism?
42. **Förstå:** Vad betyder dataintegritet (*data integrity*) i säkerhetssammanhang? Vilket regelverk nämns som exempel?

## Del 7 - Kryptering och maskning

43. **Förstå:** Vad är kryptering? Vilka tre syften kan den ha enligt kapitlet?
44. **Förstå:** Kapitlet nämner fyra krypteringsmetoder men beskriver tre av dem närmare: *hash*, *private-key* och *public-key*. Förklara hur de skiljer sig åt.
45. **Förstå:** Varför avråder kapitlet från att använda enkel DES?
46. **Förstå:** I vilka situationer är kryptering med publik nyckel (*public-key*) särskilt användbar enligt kapitlet? Nämn några metoder.
47. **Reflektera:** Kapitlet beskriver hashning som en form av kryptering som går att vända om algoritmerna är kända. Det stämmer inte med hur hashning brukar beskrivas i dag. Vad är den viktigaste skillnaden mellan hashning och kryptering? Varför anses MD5 och SHA-1 i dag vara olämpliga för säkerhetsändamål?
48. **Förstå:** Vad är maskning eller förvrängning av data (*masking* och *obfuscation*)? Vad ska bevaras när data maskeras?
49. **Förstå:** Förklara skillnaden mellan beständig maskning (*persistent data masking*) och dynamisk maskning (*dynamic data masking*).
50. **Förstå:** Vad är skillnaden mellan *in-flight* och *in-place* beständig maskning? Varför rekommenderar kapitlet oftast *in-flight*?
51. **Tillämpa:** Para ihop maskningsmetoden med rätt exempel.

    | Metod | Exempel |
    |---|---|
    | 1. *Substitution* | A. Alla födelsedatum flyttas slumpmässigt upp till 20 dagar framåt eller bakåt. |
    | 2. *Shuffling* | B. Kolumnen med fritextkommentarer ersätts överallt med texten "Detta är en kommentar". |
    | 3. *Temporal variance* | C. Löner justeras slumpmässigt med upp till plus eller minus 5 procent. |
    | 4. *Value variance* | D. Förnamn byts ut mot slumpvis valda namn ur en namnlista. |
    | 5. *Nulling or deleting* | E. Kundnumret maskeras så att samma ursprungsvärde alltid ger samma nya, unika värde. |
    | 6. *Expression masking* | F. Leverantörsnamnen blandas om mellan fakturorna. |
    | 7. *Key masking* | G. Kolumnen med personnummer töms helt i testmiljön. |

52. **Tillämpa:** En yrkeshögskola vill kopiera sitt elevregister till en testmiljö så att en konsult kan utveckla en ny närvarofunktion. Vilken typ av maskning och vilka maskningsmetoder passar för fälten namn, personnummer, e-postadress, närvarodatum och elev-id? Motivera.

## Del 8 - Nätverkssäkerhet och typer av datasäkerhet

53. **Förstå:** Vad är skillnaden mellan *data-at-rest* och *data-in-motion*? Varför räcker det inte längre att lita på brandväggen?
54. **Förstå:** Förklara kort följande begrepp: bakdörr (*backdoor*), *bot* eller *zombie*, *cookie*, brandvägg (*firewall*), perimeter och DMZ.
55. **Tillämpa:** Rita ett Mermaid-diagram som visar hur en DMZ placeras mellan internet och organisationens interna system, ungefär som figur 64 i kapitlet. Markera var brandväggarna sitter.
56. **Förstå:** Vad är ett superanvändarkonto (*Super User Account*)? Hur ska behörigheten till ett sådant konto hanteras?
57. **Förstå:** Vad är en *key logger* och hur hamnar den ofta på en dator?
58. **Förstå:** Vad är penetrationstestning? Varför menar kapitlet att den inte ska leda till skuldbeläggning?
59. **Förstå:** Vad är ett VPN (*Virtual Private Network*) och hur skyddar det data?
60. **Förstå:** Vad innebär principen *least privilege*? Varför ska åtkomst till känslig data ges genom att behörighet beviljas (*opt-in*)?
61. **Förstå:** Varför kallas fysisk säkerhet (*facility security*) för den första försvarslinjen? Vilken är den svagaste punkten enligt kapitlet?
62. **Förstå:** Vilka standarder för säkerhet i mobila enheter (*device security*) nämner kapitlet?
63. **Förstå:** Vad är *single sign-on*? Varför rekommenderar kapitlet att e-post- och nätverks-id inte ska innehålla anställningsnummer?
64. **Förstå:** Vad säger kapitlet om tillfälliga lösenord för nya konton? Vad säger det om hur ofta lösenord bör bytas och vilken risk finns med täta byten?
65. **Reflektera:** Kapitlet rekommenderar att lösenord byts var 45 till 180 dagar. I dag avråder bland annat NIST (*National Institute of Standards and Technology*) i sin vägledning SP 800-63B från regelbundna, tvingade lösenordsbyten. Varför har synen ändrats? Vad rekommenderas i stället?
66. **Förstå:** Vad är tvåfaktorsautentisering (*two-factor identification*)? Vilka användare ska enligt kapitlet alltid använda det?
67. **Förstå:** Varför ska konfidentiell information inte skickas via e-post, chatt eller sociala medier enligt avsnittet om elektronisk kommunikation?

## Del 9 - Konfidentiell och reglerad data

68. **Förstå:** Vilka två begrepp styr säkerhetsbegränsningar enligt kapitlet? Vad är skillnaden mellan *need-to-know* och *allowed-to-know*?
69. **Förstå:** Varför kan en datamängd bara ha en konfidentialitetsnivå men flera regulatoriska kategorier? Hur bestäms konfidentialitetsnivån?
70. **Förstå:** Beskriv de fem konfidentialitetsnivåerna: *for general audiences*, *internal use only*, *confidential*, *restricted confidential* och *registered confidential*.
71. **Tillämpa:** Placera följande information på lämplig konfidentialitetsnivå och motivera: en produktkatalog, en intern telefonlista, ett kundavtal med sekretessklausul, lönelistan för hela företaget och ritningarna till en ny, ännu inte patenterad produkt.
72. **Förstå:** Varför säger konfidentialitetsnivån ingenting om regulatoriska krav? Ge ett exempel.
73. **Förstå:** Varför rekommenderar kapitlet att regelverk samlas i ett fåtal regulatoriska familjer? Hur många kategorier anses vara lagom?
74. **Förstå:** Beskriv de fyra exempelfamiljerna: PII (*Personal Identification Information*), finansiellt känslig data, PHI (*Personal Health Information*) och utbildningsdata (*educational records*).
75. **Förstå:** Vad är PCI-DSS (*Payment Card Industry Data Security Standard*)? Varför är den intressant, trots att den inte är en lag?
76. **Förstå:** Vad är skillnaden mellan hur Sarbanes-Oxley och lagar om insiderhandel påverkar finansiell data?
77. **Tillämpa:** Kapitlet är skrivet med amerikanska regelverk i fokus. Vilka svenska eller europeiska regelverk motsvarar ungefär familjerna PII, PHI och utbildningsdata för en svensk yrkeshögskola? Ge minst ett exempel för varje familj.

## Del 10 - Systemrisker, hackare, social manipulation och skadlig kod

78. **Förstå:** Vad är missbruk av överdrivna behörigheter (*abuse of excessive privilege*)? Varför får många användare mer behörighet än de behöver?
79. **Förstå:** Vad är åtkomstkontroll på frågenivå (*query-level access control*)? Varför krävs ofta automatiserade verktyg för att den ska fungera?
80. **Förstå:** Vad är missbruk av legitima behörigheter (*abuse of legitimate privilege*)? Förklara skillnaden mellan avsiktligt och oavsiktligt missbruk. Vilket är vanligast?
81. **Förstå:** Vad är obehörig upphöjning av behörighet (*unauthorized privilege elevation*)? Hur kan den förhindras?
82. **Förstå:** Varför ökar tjänstekonton (*service accounts*) och delade konton (*shared accounts*) risken? Hur ska de hanteras?
83. **Förstå:** Vad är skillnaden mellan IDS (*Intrusion Detection System*) och IPS (*Intrusion Prevention System*)? Varför behövs IPS även när säkerhetsuppdateringar installeras regelbundet?
84. **Förstå:** Vad är SQL-injektion (*SQL injection*)? Hur minskas risken enligt kapitlet?
85. **Förstå:** Varför är standardlösenord (*default passwords*) en risk? Vad ska göras efter varje installation?
86. **Förstå:** Varför är säkerhetskopior en säkerhetsrisk? Hur ska de skyddas och var ska nycklarna förvaras?
87. **Förstå:** Vad är skillnaden mellan en *white hat*- och en *black hat*-hackare? Varför behövs etiska hackare?
88. **Förstå:** Vad är social manipulation (*social engineering*) och nätfiske (*phishing*)? Vad menas med *spear-phishing for whales*?
89. **Tillämpa:** Para ihop typen av skadlig kod med rätt beskrivning.

    | Typ | Beskrivning |
    |---|---|
    | 1. *Adware* | A. Ett program som sprider sig själv över nätverket och förbrukar stora mängder bandbredd. |
    | 2. *Spyware* | B. Ett program som döljer sig i till synes legitim programvara och sedan till exempel installerar en *key logger*. |
    | 3. Trojansk häst | C. Ett program som följer med en gratis nedladdning och i smyg spårar vad användaren gör på nätet. |
    | 4. Virus | D. Ett program som övervakar vilka webbplatser som besöks för att bygga köpprofiler som säljs vidare. |
    | 5. Mask (*worm*) | E. Ett program som fäster sig vid en körbar fil och aktiveras när filen öppnas. |

90. **Förstå:** Vilka källor till skadlig kod tar kapitlet upp? Vilka mönster kan e-postsystem använda för att filtrera bort skräppost?
91. **Reflektera:** Har du själv fått ett e-postmeddelande eller sms som försökte lura dig att lämna ut uppgifter? Vad avslöjade det? Vilka av kapitlets kännetecken på nätfiske och skräppost kände du igen?

## Del 11 - Krav, policyer, standarder och roller

92. **Förstå:** Varför finns det inget givet sätt att införa datasäkerhet enligt kapitlet? Vad förväntas organisationerna göra i stället?
93. **Förstå:** Vilka tre slags krav behöver hållas isär när kraven på datasäkerhet identifieras?
94. **Förstå:** Vad avgör hur strikt datasäkerheten behöver vara i en viss organisation? Vilka verktyg hjälper till att kartlägga säkerhetsbehoven i verksamhetens processer?
95. **Förstå:** Varför bör organisationen föra en central förteckning över relevanta regelverk? Vilka kolumner innehåller exemplet i tabell 13?
96. **Tillämpa:** Gör en egen förteckning enligt tabell 13 för en svensk webbutik. Ta med minst tre regelverk, till exempel GDPR, PCI-DSS och bokföringslagen.
97. **Förstå:** Vad är en säkerhetspolicy? Varför måste den gå att revidera (*auditable*)? Vilka juridiska följder kan en policy få?
98. **Förstå:** Beskriv de tre nivåerna av säkerhetspolicy: *Enterprise Security Policy*, *IT Security Policy* och *Data Security Policy*. Varför bör IT-säkerhetspolicyn och datasäkerhetspolicyn hållas isär?
99. **Förstå:** Vem granskar och godkänner datasäkerhetspolicyn och vem äger och förvaltar den?
100. **Förstå:** Kapitlet skriver att det ska vara lättare att följa policyn än att bryta mot den. Varför är det viktigt?
101. **Förstå:** Vad är skillnaden mellan en policy och en standard? Använd kapitlets exempel om lösenord.
102. **Förstå:** Varför ska organisationer gruppera dataspecifika regelverk i kategorier? Vad säger kapitlet om hur sammanställningar (*aggregation*) av data påverkar känsligheten?
103. **Förstå:** Vad är rollbaserad åtkomstkontroll (*role-based access control*)? Varför passar den bättre för större organisationer än behörighet på individnivå?
104. **Förstå:** Varför bör varje användare helst bara tillhöra en rollgrupp? Varför ska identitetsdata och rollmedlemskap hanteras centralt?
105. **Förstå:** Vilka två sätt att definiera och organisera roller beskriver kapitlet? Vad är utgångspunkten för respektive sätt?
106. **Tillämpa:** Gör en rolltilldelningsmatris (*role assignment grid*) enligt tabell 14 för en yrkeshögskola. Använd konfidentialitetsnivåerna *General Audience*, *Confidential* och *Restricted Confidential* som kolumner och *Not Regulated*, *PII* och *Educational Records* som rader. Föreslå en roll för varje ruta.
107. **Tillämpa:** Rita rollhierarkin i figur 65 som ett Mermaid-diagram. Visa arbetsenheterna, deras behörigheter (CREATE, READ, UPDATE, DELETE) och vilka användare som hör till vilken enhet.

## Del 12 - Riskbedömning, kontroller och efterlevnad

108. **Förstå:** Vilka tre saker ska bedömas för varje system när de nuvarande säkerhetsriskerna bedöms? Varför ska resultatet dokumenteras?
109. **Förstå:** Vem har huvudansvaret för att införa och administrera datasäkerhetspolicyn?
110. **Förstå:** Vilka sex områden ska kontroller och procedurer minst omfatta?
111. **Tillämpa:** Kapitlet ger exemplet att policyn "upprätthåll lämpliga användarbehörigheter" kan ha kontrollmålet "granska DBA- och användarbehörigheter varje månad". Formulera ett eget kontrollmål och tre procedurer för policyn "behörigheter ska tas bort när en anställd slutar".
112. **Förstå:** Vem ansvarar för att bestämma konfidentialitetsnivån för data? Hur ska dokument och rapporter märkas och vad gäller för omärkta dokument?
113. **Förstå:** Hur kan databasvyer (*views*) och maskning användas för att styra vilken data som är tillgänglig?
114. **Förstå:** Kapitlet räknar upp fyra risker med att sakna automatiserad övervakning. Vilka är de?
115. **Förstå:** Varför bör revisionsuppgifter vara åtskilda från databasadministratörerna? Vilka fördelar har en nätverksbaserad revisionsenhet (*network-based audit appliance*)?
116. **Förstå:** Vad ingår i att hantera regelefterlevnad? Varför är "var försiktig" inte ett bra krav?
117. **Förstå:** Varför kräver kontroller för efterlevnad revisionsspår (*audit trails*)? Använd kapitlets exempel om utbildning.
118. **Förstå:** Vad är syftet med en revision av datasäkerhet? Varför måste revisorn vara oberoende och varför är revision inte ett sätt att hitta syndabockar?
119. **Förstå:** Nämn minst fem av de tester och kontroller som en revision kan innehålla.
120. **Förstå:** Kapitlet skriver att revision av datasäkerhet inte ersätter hantering av datasäkerhet. Vad menas med det?

## Del 13 - Verktyg, tekniker och mått

121. **Förstå:** Beskriv kort verktygen i kapitlet: antivirusprogram, HTTPS, teknik för identitetshantering, IDS och IPS, brandväggar, spårning av metadata och verktyg för maskning och kryptering.
122. **Förstå:** Vad är LDAP (*Lightweight Directory Access Protocol*) och vad är en lösenordshanterare (*password safe*)?
123. **Förstå:** Kapitlet diskuterar en risk med att spåra metadata om känslig data. Varför anser kapitlet ändå att nyttan är mycket större än risken?
124. **Förstå:** Vad är en CRUD-matris och vad står bokstäverna för? Vad lägger CRUDE till?
125. **Tillämpa:** Gör en CRUD-matris för en liten webbutik med rollerna kund, kundtjänst, lagerpersonal och ekonomi och dataområdena kunduppgifter, order, lagersaldo och betalningar.
126. **Förstå:** Varför ska säkerhetsuppdateringar installeras omedelbart och varför ska användarna inte kunna skjuta upp dem?
127. **Förstå:** Varför ska säkerhets- och regulatoriska klassningar finnas i metadata? Vad kan klassningarna användas till?
128. **Förstå:** Vad ska mått på datasäkerhet åstadkomma? Varför är det bättre med ett fåtal mått som går att agera på än sidor med orelaterade indikatorer? Varför behövs ett utgångsvärde (*baseline*)?
129. **Förstå:** Beskriv kort de fem grupperna av mått: *security implementation*, *security awareness*, *data protection*, *security incident* och *confidential data proliferation*. Ge ett exempel för var och en.
130. **Förstå:** Varför ska säkerhetskrav identifieras redan i analysfasen av ett projekt?
131. **Förstå:** Hur kan krypterad data sökas effektivt enligt kapitlet?
132. **Förstå:** Vad är sanering av dokument (*document sanitization*)? Ge ett exempel på när det är viktigt.
133. **Tillämpa:** Föreslå fem konkreta mått på datasäkerhet för en kommun. Välj mått från minst tre av de fem grupperna i fråga 129 och beskriv hur varje mått skulle samlas in.

## Del 14 - Införande, outsourcing, moln och styrning

134. **Förstå:** Vad avgör hur datasäkerhet införs i en organisation?
135. **Förstå:** Kapitlet räknar upp sex sätt att öka efterlevnaden: utbildning, konsekventa policyer, mätning av nyttan, säkerhetskrav på leverantörer, känsla av brådska och löpande kommunikation. Förklara kort vad varje sätt innebär.
136. **Förstå:** Hur fördelas ansvaret mellan dataförvaltare och informationssäkerhetsteamet enligt avsnittet om organisation och kulturförändring?
137. **Förstå:** Vad kan hända om säkerhetsåtgärder införs utan hänsyn till kunders och anställdas förväntningar?
138. **Förstå:** Varför måste varje *entitlement* granskas när ett system införs?
139. **Förstå:** Förklara påståendet "*Anything can be outsourced except liability*".
140. **Förstå:** Vilka delar av IT bör enligt kapitlet behållas internt vid outsourcing? Vad kan överlåtas till leverantören?
141. **Förstå:** Nämn minst sex av de kontrollmekanismer som kapitlet rekommenderar vid outsourcing.
142. **Förstå:** Hur kan CRUD-matriser och RACI-matriser (*Responsible, Accountable, Consulted, Informed*) hjälpa vid outsourcing?
143. **Förstå:** Varför behöver organisationer se över sin datasäkerhetspolicy när de använder molntjänster, även om de inte själva har flyttat något till molnet?
144. **Tillämpa:** En skola ska börja använda en molnbaserad lärplattform. Formulera minst fem frågor om delat ansvar (*shared responsibility*) som skolan bör ställa till leverantören innan avtalet skrivs.
145. **Förstå:** Vad är datasäkerhetsarkitektur och vad påverkar den? Vilka tre slags integrationer är arkitekturen särskilt viktig för?

## Del 15 - Fördjupning och diskussion

> [!TIP]
> Dessa frågor passar bra att diskutera i grupp.

146. **Reflektera:** Kapitlet beskriver ett ständigt avvägande mellan säkerhet och tillgänglighet. Ge ett exempel från en arbetsplats, skola eller förening där säkerhetsreglerna var så krångliga att människor började gå runt dem. Hur kunde reglerna ha utformats i stället?
147. **Reflektera:** Kapitlet skrevs 2017. Sedan dess har GDPR börjat gälla, molntjänster och AI-tjänster blivit vardag och utpressningsprogram (*ransomware*) blivit ett av de största hoten. Vilka delar av kapitlet håller fortfarande och vilka behöver kompletteras?
148. **Reflektera:** Många organisationer arbetar i dag efter principen *zero trust*, där ingen användare eller enhet litas på bara för att den befinner sig innanför perimetern. Hur förhåller sig det till kapitlets beskrivning av brandväggar, perimeter och DMZ?
149. **Reflektera:** Kapitlet skriver att människan ofta är den svagaste länken. Är det rättvist? Vad kan en organisation göra för att människor i stället ska bli en styrka i säkerhetsarbetet?
150. **Reflektera:** Koppla ihop kapitel 2, 3 och 7. Hur hänger dataetik, datastyrning och datasäkerhet ihop? Kan en organisation ha god datasäkerhet men ändå hantera data oetiskt?
