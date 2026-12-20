# Svarsstöd: Instuderingsfrågor om datasäkerhet

> [!NOTE]
> Det här är ett stöd för läraren och för gemensam genomgång. Svaren är korta och pekar ut de nyckelpunkter som ett bra svar bör innehålla. Reflektionsfrågorna och de flesta tillämpningsfrågorna har inga givna svar, men här står vad ett bra resonemang bör ta upp. Sidhänvisningarna gäller DMBOK, kapitel 7 (s. 217-267).

## Del 1 - Vad är datasäkerhet?

1. Planering, utveckling och genomförande av säkerhetspolicyer och procedurer som ger rätt autentisering (*authentication*), auktorisering (*authorization*), åtkomst (*access*) och granskning (*auditing*) av data och informationstillgångar.
2. Att skydda informationstillgångar i linje med regelverk om integritet och sekretess, avtal och verksamhetens krav.
3. Intressenter: kunder, patienter, elever, medborgare, leverantörer och partner har behov av integritet och sekretess och alla i organisationen ska vara ansvarsfulla förvaltare av deras data. Myndighetskrav: lagar som skyddar intressenter, ibland genom att begränsa åtkomst och ibland genom att kräva öppenhet. Affärsmässiga egenintressen: organisationens egen data, till exempel affärshemligheter och kunskap om kunder, ger konkurrensfördelar som går förlorade vid stöld. Legitima behov av åtkomst: personer i vissa roller måste kunna använda och underhålla data. Avtalsförpliktelser: till exempel PCI-standarden och sekretessavtal kräver att viss data skyddas på bestämda sätt.
4. Datasäkerhet handlar både om att stänga ute obehöriga och om att släppa in behöriga. Om åtkomsten blir för begränsad kan människor inte utföra sitt arbete, verksamheten tar skada och människor börjar ofta gå runt reglerna.
5. Säkerheten ska vara lagom: tillräcklig för att skydda data men inte så betungande att den hindrar användarna från att göra sitt jobb.
6. Ett bra svar ger ett konkret krav för varje källa, till exempel patienternas förväntan på sekretess (intressenter), patientdatalagen och GDPR (myndighetskrav), skydd av egna rutiner och statistik (egenintressen), att läkare och sjuksköterskor snabbt kommer åt journalen i akuta lägen (legitim åtkomst) och krav i avtalet med systemleverantören (avtal).

## Del 2 - Kontextdiagrammet för datasäkerhet

7. Möjliggöra lämplig och förhindra olämplig åtkomst till organisationens datatillgångar. Förstå och följa alla relevanta regelverk och policyer för integritet, skydd och sekretess. Säkerställa att alla intressenters behov av integritet och sekretess upprätthålls och granskas.
8. *Identify Relevant Data Security Requirements* (P), *Define Data Security Policy* (C), *Define Data Security Standards* (D), *Assess Current Security Risks* (P) och *Implement Controls and Procedures* (O).
9. Indata: affärsmål och strategi, affärsregler och processer, regulatoriska krav, standarder för företagsarkitektur och företagets datamodell. Leveranser: datasäkerhetsarkitektur, datasäkerhetspolicyer, standarder för integritet och sekretess, åtkomstkontroller, vyer för regelefterlevande åtkomst, dokumenterade säkerhetsklassningar, historik över autentisering och användaråtkomst samt revisionsrapporter.
10. Mått på genomförande (*security implementation*), mått på säkerhetsmedvetenhet (*security awareness*), mått på dataskydd (*data protection*), mått på säkerhetsincidenter (*security incident*) och spridningstakt för konfidentiell data (*confidential data proliferation rate*).
11. Leverantörer: tillsynsmyndigheter och företagsarkitekter, eftersom de bidrar med krav och standarder (även IT-styrgruppen och staten). Deltagare: dataförvaltare, internrevisorer och informationssäkerhetsteamet, eftersom de utför arbetet (även processanalytiker). Konsumenter: verksamhetens användare och externa revisorer (*regulatory auditors*), eftersom de använder data och resultaten av arbetet.

## Del 3 - Drivkrafter

12. Riskminskning och affärstillväxt. De kan stödja varandra om de integreras i en sammanhållen strategi för informationshantering och skydd: säker data minskar risken och ger samtidigt konkurrensfördelar.
13. Risker kopplade till regelefterlevnad, förvaltaransvar (*fiduciary responsibility*) gentemot företaget och aktieägarna, anseende samt det juridiska och moraliska ansvaret att skydda känslig information om anställda, partner och kunder. Böter och förlorat kundförtroende nämns som följder.
14. Utan en samordnad insats hittar varje verksamhetsdel sina egna lösningar, vilket ökar kostnaderna och kan minska säkerheten eftersom skyddet blir ojämnt.
15. Identifiera och klassificera känsliga datatillgångar. Lokalisera var den känsliga datan finns i organisationen. Bestämma hur varje tillgång behöver skyddas. Identifiera hur informationen samverkar med verksamhetens processer.
16. Ett enda intrång kan då orsaka mycket stor skada.
17. Externa hot: hackare och kriminella. Interna risker: anställda och processer. Kapitlet lyfter särskilt fram okunskap hos anställda som inte förstod att informationen var känslig eller som gick runt säkerhetspolicyer. Exempel är försäljningsdata på en hackad webbserver, en personaldatabas på en konsults stulna dator och okrypterade affärshemligheter på en chefs försvunna dator.
18. Säker informationshantering ger kunderna förtroende och gör det möjligt att genomföra affärer på nätet. Pålitliga informationssystem blir en konkurrensfördel.
19. Säkerhetsklassningar och regulatorisk känslighet kan fångas i metadata på dataelement- och datamängdsnivå och följa med datan genom organisationen. Med en gemensam standard vet alla delar av organisationen vilken skyddsnivå datan kräver. Det minskar kostnaderna, förbättrar kvaliteten och bygger förtroende. Säkerhetsmetadata blir därmed i sig en strategisk tillgång.

## Del 4 - Mål och principer

20. *Collaboration*: datasäkerhet är ett samarbete mellan flera parter. *Enterprise approach*: standarder och policyer gäller konsekvent i hela organisationen. *Proactive management*: arbetet ska vara proaktivt och dynamiskt, engagera intressenter, hantera förändring och övervinna organisatoriska flaskhalsar. *Clear accountability*: roller och ansvar ska vara tydligt definierade. *Metadata-driven*: säkerhetsklassning är en självklar del av datadefinitionerna. *Reduce risk by reducing exposure*: minimera spridningen av känslig data.
21. IT-säkerhetsadministratörer, dataförvaltare och datastyrning, interna och externa revisorer samt juridiska avdelningen.
22. En obruten kedja av ansvar för data när den förflyttas mellan organisationer och roller, så att det alltid går att säga vem som ansvarar för datan och vad som har hänt med den.
23. Ett bra svar ger exempel som kopior av produktionsdatabasen för test, exportfiler i utvecklarnas egna miljöer och kalkylblad som används som testdata. Förslagen bör ta upp maskning, syntetisk testdata, begränsad åtkomst och rutiner för att radera kopior.

## Del 5 - Sårbarhet, hot och risk

24. En svaghet eller defekt i ett system som gör att det kan angripas framgångsrikt, ett hål i försvaret. Exempel: datorer utan aktuella säkerhetsuppdateringar, webbsidor utan starka lösenord, användare som inte är utbildade i att låta bli bilagor från okända avsändare och programvara som inte skyddas mot kommandon som ger angriparen kontroll.
25. De skyddas ofta sämre. Slutsatsen är att produktionsdata ska hållas borta från miljöer som inte är produktion.
26. En möjlig skadlig handling mot organisationen, internt eller externt. En oinformerad anställd kan skada organisationen utan att veta om det. Varje hot bör matchas mot en förmåga som förhindrar det eller begränsar skadan.
27. Både möjligheten till förlust och det som orsakar den möjliga förlusten. Faktorer: sannolikhet och frekvens, typ och omfattning av skada (även för anseendet), effekt på intäkter och verksamhet, kostnad för att åtgärda skadan, kostnad för att förebygga hotet och den troliga angriparens mål eller avsikt.
28. Efter hur allvarlig skadan kan bli, efter hur sannolik den är eller genom en kombination. Lätt utnyttjade sårbarheter ger högre sannolikhet. Prioriteringen ska vara en formell process bland intressenterna.
29. 1-B, 2-C, 3-A.
30. Riskklassificeringen beskriver hur känslig datan är och hur sannolikt det är att någon vill komma åt den i skadligt syfte. Den används för att avgöra vilka roller som får åtkomst. CRD: personuppgifter med högt direkt ekonomiskt värde som eftersträvas aktivt, där läckage skadar både individer och företaget genom böter, kostnader och skadat anseende. HRD: data med möjligt direkt ekonomiskt värde som ger konkurrensfördelar och vars förlust kan leda till förlorade affärer, böter och skadat anseende. MRD: företagsinformation med litet värde för utomstående, men där obehörig användning ändå skulle skada företaget.
31. Om en användares behörighet ger tillgång till en sammanställning där någon enda uppgift är högt klassad, får hela sammanställningen den höga klassningen och ska skyddas därefter.
32. Det kan finnas en särskild informationssäkerhetsgrupp, oftast inom IT. Större organisationer har ofta en CISO, en chef för informationssäkerhet som rapporterar till CIO eller VD. I organisationer utan särskild personal hamnar ansvaret hos dem som arbetar med *data management*. *Data management* behöver alltid vara inblandat.
33. IT och *data management* saknar ofta en organiserad process för att dela regulatoriska krav och säkerhetskrav. De behöver en standardprocedur för att informera varandra om regelverk, hot och skyddskrav i början av varje utvecklings- eller installationsprojekt.
34. Att kategorisera all information i organisationen. Utan en datamodell går det inte att veta var den känsliga informationen finns och då går det inte att bygga ett heltäckande skydd.

## Del 6 - Säkerhetsprocesser och övervakning

35. *Access*, *Audit*, *Authentication* och *Authorization*. E står för *Entitlement* och har lagts till för att stödja regelefterlevnad.
36. *Authentication* kontrollerar att användaren är den hon utger sig för att vara, till exempel med lösenord, säkerhetsdosa eller fingeravtryck. *Authorization* ger användaren behörighet till vissa vyer av data utifrån hennes roll.
37. Som verb: att aktivt vara ansluten till ett informationssystem och arbeta med datan. Som substantiv: att personen har en giltig behörighet till datan.
38. Summan av alla dataelement som exponeras för en användare genom ett enda behörighetsbeslut. En ansvarig chef måste besluta att personen har rätt till informationen. Inventeringen behövs för att kunna avgöra vilka regulatoriska krav och sekretesskrav som gäller.
39. Den måste genomföras av en tredje part, som kan vara intern eller extern.
40. a) *Authentication*. b) *Authorization* (beslutet bygger på en *entitlement*). c) *Audit*. d) *Access*. e) *Entitlement*.
41. Aktiv övervakning sker i realtid och larmar eller avbryter misstänkt aktivitet. Den är en upptäcktsmekanism. Passiv övervakning tar ögonblicksbilder med jämna mellanrum och jämför trender mot ett riktmärke. Den är en bedömningsmekanism.
42. Att data är hel, det vill säga skyddad mot otillbörlig ändring, borttagning eller tillägg. Sarbanes-Oxley nämns som exempel eftersom lagen reglerar hur finansiell information får skapas och ändras.

## Del 7 - Kryptering och maskning

43. Att översätta klartext till komplexa koder. Syftena är att dölja skyddad information, bekräfta att en överföring är fullständig och bekräfta avsändarens identitet.
44. *Hash*: algoritmer omvandlar data till en matematisk representation, ofta för att kontrollera integritet eller identitet. *Private-key*: samma nyckel används för att kryptera och dekryptera, så både avsändare och mottagare måste ha den. *Public-key*: avsändaren använder en öppen publik nyckel och mottagaren en hemlig privat nyckel.
45. Den är sårbar för många enkla attacker.
46. När många källor ska skicka skyddad information till ett fåtal mottagare, till exempel clearinghus. Metoder: RSA, Diffie-Hellman och PGP.
47. Ett bra svar konstaterar att hashning är en envägsfunktion som inte går att vända tillbaka, medan kryptering är gjord för att kunna dekrypteras med rätt nyckel. Därför används hashning till exempel för att lagra lösenord och kontrollera integritet. MD5 och SHA-1 anses olämpliga eftersom det har visat sig gå att ta fram kollisioner, det vill säga två olika indata med samma hashvärde. I dag rekommenderas till exempel SHA-2 eller SHA-3 för integritet och särskilda algoritmer som bcrypt eller Argon2 för lösenord.
48. Att göra data mindre tillgänglig genom att ta bort, blanda om eller på annat sätt ändra hur den ser ut. Datans betydelse och relationerna till andra datamängder, till exempel främmande nycklar, ska bevaras och de nya värdena ska fortfarande vara giltiga.
49. Beständig maskning ändrar datan permanent och oåterkalleligt, oftast när data förs från produktion till test eller utveckling. Dynamisk maskning ändrar bara hur datan visas för användaren eller systemet, medan den underliggande datan är oförändrad. Exemplet i kapitlet är ett personnummer som visas som ***-**-6789 för kundtjänst.
50. *In-flight*: datan maskeras medan den förflyttas mellan källa och mål. *In-place*: datan läses, maskeras och skriver över originalet på samma plats. *In-flight* är säkrare eftersom ingen mellanliggande fil eller databas med omaskerad data skapas och processen kan köras om. Om *in-place* misslyckas halvvägs kan det vara svårt att återställa datan.
51. 1-D, 2-F, 3-A, 4-C, 5-G, 6-B, 7-E.
52. Beständig maskning, helst *in-flight*. Ett bra förslag: namn med *substitution*, personnummer med *nulling* eller *randomization*, e-post med *substitution* eller *expression masking* till en ofarlig domän, närvarodatum med *temporal variance* om datumen inte behövs exakt för funktionen och elev-id med *key masking* så att kopplingarna mellan tabellerna bevaras.

## Del 8 - Nätverkssäkerhet och typer av datasäkerhet

53. *Data-at-rest* är lagrad data. *Data-in-motion* är data som förflyttas över ett nätverk. Brandväggen räcker inte eftersom skadlig kod, förgiftad e-post och social manipulation tar sig förbi den. Varje dator behöver ett eget skydd och webbservrar behöver avancerat skydd eftersom de är exponerade mot hela internet.
54. Bakdörr: en förbisedd eller dold väg in i ett system som går förbi lösenordskravet, till exempel standardlösenord som aldrig ändrats. *Bot* eller *zombie*: en dator som tagits över och fjärrstyrs för till exempel skräppost eller attacker och ett nätverk av sådana kallas *botnet*. *Cookie*: en liten fil som en webbplats lägger på datorn för att känna igen besökare, vilket väcker integritetsfrågor. Brandvägg: programvara eller hårdvara som filtrerar nätverkstrafik och kan stoppa reglerad information från att lämna nätverket (*Data Loss Prevention*). Perimeter: gränsen mellan organisationens miljöer och externa system. DMZ: en zon i utkanten av organisationen med brandväggar både mot internet och mot den interna miljön, där data som passerar mellan organisationer kan mellanlagras.
55. Exempel på diagram:

    ```mermaid
    flowchart LR
        I["Internet"]
        FW1{{"Brandvägg"}}
        D["DMZ<br/>t.ex. webbserver och filöverföring"]
        FW2{{"Brandvägg"}}
        S["Interna system"]
        I --- FW1 --- D --- FW2 --- S
    ```

    Ett bra diagram visar att det finns en brandvägg på båda sidor om DMZ:n.
56. Ett konto med administratörs- eller *root*-behörighet som bara ska användas i nödfall. Inloggningsuppgifterna ska vara mycket väl skyddade, bara lämnas ut i nödfall efter dokumentation och godkännande och gälla under kort tid. Behörigheten kan begränsas i tid, per användar-id eller plats.
57. Ett angreppsprogram som registrerar alla tangenttryckningar och skickar dem vidare över internet, så att lösenord och dokument fångas. Den installeras ofta via en infekterad webbplats eller en skadlig nedladdning.
58. En etisk hackare, intern eller inhyrd, försöker ta sig in i systemet utifrån på samma sätt som en kriminell hackare för att hitta sårbarheter innan systemet släpps. All programvara innehåller okända sårbarheter, så att hitta dem är en löpande process. Målet är säkerhetsuppdateringar, inte att peka ut skyldiga.
59. En krypterad "tunnel" genom det osäkra internet in i organisationens miljö. Användaren autentiseras med flera element mot en brandvägg i perimetern och all överförd data krypteras starkt.
60. En användare, process eller ett program ska bara få tillgång till den information som det legitima syftet kräver. *Opt-in* innebär att ingen ser något utan att uttryckligen ha fått behörighet, vilket gör att utgångsläget är stängt.
61. Den fysiska miljön är det första som en angripare måste ta sig förbi. Minst ett låst datacenter med åtkomst bara för behöriga. Människan är den svagaste punkten, så anställda behöver verktyg och utbildning.
62. Policyer för anslutning med mobila enheter, lagring av data på bärbara enheter och media (till exempel USB-minnen), radering och kassering av enheter enligt policyer för informationshantering, installation av skydd mot skadlig kod och krypteringsprogram samt medvetenhet om sårbarheter.
63. Ett identitetshanteringssystem där användaren loggar in en gång och sedan autentiseras mot en central användarkatalog för alla system. Anställningsnummer är inte allmänt kända utanför organisationen och utgör information som ska skyddas i systemen. Namn är dessutom mer användbara för kontakt.
64. Ett genererat tillfälligt lösenord ska upphöra att gälla direkt efter första användningen och tomma lösenord ska inte tillåtas. Kapitlet anger byte var 45 till 180 dagar men varnar för att för täta byten får anställda att skriva ner sina lösenord.
65. Ett bra svar konstaterar att tvingade byten leder till förutsägbara mönster som "Sommar2026!" följt av "Host2026!", nedskrivna lösenord och mer arbete för användarna utan att säkerheten blir bättre. NIST rekommenderar i stället långa lösenord eller lösenfraser, kontroll mot listor över läckta och vanliga lösenord, byte bara när det finns tecken på att lösenordet har läckt, lösenordshanterare och flerfaktorsautentisering.
66. Inloggning som kräver ytterligare en faktor utöver lösenordet, till exempel en kod till mobilen, en fysisk dosa eller biometri. Alla användare med behörighet till mycket känslig information ska använda det för att logga in i nätverket.
67. Kommunikationen kan läsas eller avlyssnas av utomstående och avsändaren förlorar kontrollen över informationen när den har skickats, eftersom den kan vidarebefordras utan avsändarens vetskap. Sociala medier, bloggar, wikis och forum ska betraktas som osäkra.

## Del 9 - Konfidentiell och reglerad data

68. Konfidentialitetsnivå och reglering. *Need-to-know* gäller konfidentiell information som organisationen själv har bestämt att bara vissa ska få veta. *Allowed-to-know* gäller reglerad information där externa regler avgör vem som får ta del av den.
69. Konfidentialitetsnivån sätts internt utifrån den känsligaste uppgiften i datamängden och det kan bara finnas en högsta nivå. Regulatoriska kategorier kommer utifrån och är additiva: samma datamängd kan omfattas av flera regelverk samtidigt och kraven från alla ska följas.
70. *For general audiences*: tillgänglig för alla, även allmänheten. *Internal use only*: begränsad till anställda, liten risk om den sprids, får visas men inte kopieras utanför organisationen. *Confidential*: får inte delas externt utan sekretessavtal och kundkonfidentiell information får inte delas med andra kunder. *Restricted confidential*: bara för vissa roller med *need-to-know*, kan kräva särskild prövning. *Registered confidential*: så känslig att alla som tar del av den måste skriva under ett juridiskt avtal och ta ansvar för sekretessen.
71. Ett rimligt svar: produktkatalog *for general audiences*, telefonlista *internal use only*, kundavtal *confidential*, lönelista *restricted confidential* och ritningarna *registered confidential* eller *restricted confidential*. Motiveringen är viktigare än exakt nivå.
72. Konfidentialitetsnivån beskriver bara hur hemlig informationen är internt. Den säger till exempel inte att viss data inte får lämna ursprungslandet eller att vissa anställda inte får se viss information enligt HIPAA.
73. Det finns många överlappande regelverk som i grunden kräver liknande skyddsåtgärder. Att samla dem i familjer gör det enklare att förstå och genomföra kraven. Nio eller färre kategorier anses lagom.
74. PII: all information som kan identifiera en person, ensam eller i kombination, till exempel namn, adress, id-nummer, ålder, religion och anställningsuppgifter. Finansiellt känslig data: finansiell information som ännu inte offentliggjorts, planerade förvärv, oväntade ledningsbyten och liknande. PHI: all information om en persons hälsa eller vård, i USA reglerat av HIPAA. Utbildningsdata: all information om en persons utbildning, i USA reglerat av FERPA.
75. Den mest kända branschstandarden för datasäkerhet. Den gäller uppgifter som kan identifiera en person med ett konto i en finansiell organisation, till exempel kortnummer och utgångsdatum. Den bygger på avtal mellan kortföretagen och handlarna men är i stort sett enhetlig över hela världen och fungerar i praktiken som ett regelverk.
76. Sarbanes-Oxley begränsar och styr vem som får ändra finansiell data och säkerställer därmed integriteten. Lagar om insiderhandel påverkar alla som kan se finansiell data.
77. Ett bra svar nämner till exempel GDPR och dataskyddslagen för PII, patientdatalagen och GDPR:s regler om känsliga personuppgifter för PHI samt offentlighets- och sekretesslagen, GDPR och regler om arkivering och dokumentation av studieresultat för utbildningsdata. Det är rimligt att påpeka att GDPR täcker alla tre familjerna och att de svenska reglerna ofta kompletterar den.

## Del 10 - Systemrisker, hackare, social manipulation och skadlig kod

78. Användare med mer behörighet än arbetet kräver kan missbruka den avsiktligt eller av misstag. Det beror ofta på att det är svårt och tidskrävande att hantera behörigheter i detalj, så många får generella standardbehörigheter.
79. En mekanism som begränsar databasbehörigheter till de SQL-operationer och den data som minst krävs, ner till enskilda rader och kolumner. Att definiera och underhålla sådana regler manuellt för många användare över tid är så tidskrävande att automatiserade verktyg oftast behövs.
80. Användare missbrukar behörigheter som de faktiskt har rätt till, till exempel en vårdanställd som går förbi webbapplikationen och laddar ner alla journaler via Excel. Avsiktligt missbruk sker med flit, till exempel för att sälja data. Oavsiktligt missbruk, som är vanligast, är när en plikttrogen anställd sparar stora mängder data lokalt för arbetet och datan sedan blir sårbar om datorn stjäls eller tappas bort.
81. En angripare utnyttjar sårbarheter i databasplattformen för att gå från vanlig användare till administratör och kan sedan stänga av loggning, skapa falska konton eller flytta pengar. Den förhindras genom en kombination av IPS och åtkomstkontroll på frågenivå som upptäcker avvikande beteende.
82. De kan inte kopplas till en enskild person, vilket gör det svårt att spåra intrång. Vissa organisationer ignorerar dessutom larm från sådana konton. Tjänstekonton ska begränsas till vissa uppgifter och system, utdelning av inloggningsuppgifter ska dokumenteras och godkännas och lösenordet kan bytas vid varje utdelning. Delade konton ska utvärderas noga och aldrig användas som standard.
83. IDS upptäcker och larmar om intrång. IPS reagerar automatiskt och blockerar kända attacker. Uppdateringar installeras ofta enligt periodiska underhållscykler och mellan dem är systemen oskyddade och ibland går uppdateringar inte att installera på grund av kompatibilitetsproblem. IPS täcker den luckan.
84. En angripare för in egna SQL-satser via till exempel inmatningsfält i en webbapplikation och databasen kör dem som legitima kommandon. Det kan ge full åtkomst till databasen eller låta en vanlig användare bli DBA. Risken minskas genom att all indata saneras innan den skickas till servern.
85. Programvara skapar ofta standardkonton vid installation och lösenorden är kända för angripare. Efter varje installation ska alla standardlösenord ersättas.
86. Säkerhetskopior innehåller samma data som produktionen och kan tappas bort eller stjälas. Alla databaskopior ska krypteras och nycklarna ska hanteras säkert och finnas tillgängliga på annan plats, så att de går att använda vid en katastrof.
87. En *white hat*-hackare arbetar för att förbättra system. En *black hat*-hackare bryter sig in för att stjäla eller förstöra. Utan etiska hackare skulle sårbarheter bara upptäckas av en slump och det systematiska arbetet med säkerhetsuppdateringar bygger på deras arbete.
88. Social manipulation är när angripare lurar människor att lämna ut information eller ge åtkomst, ofta stegvis genom att samla information för att vinna nästa persons förtroende. Nätfiske är samtal, meddelanden eller e-post som lockar mottagaren att lämna ut uppgifter, ofta genom att be henne "uppdatera" eller "bekräfta" något eller genom falska webbplatser. *Spear-phishing for whales* är riktade falska meddelanden till namngivna personer i ledningen.
89. 1-D, 2-C, 3-B, 4-E, 5-A.
90. Snabbmeddelanden (*instant messaging*), sociala nätverk och skräppost. Filtreringsmönster: domäner kända för skräppost, många mottagare i kopia eller dold kopia, meddelanden som bara består av en bild som länk och vissa ord eller textsträngar.
91. Ett bra svar beskriver konkreta kännetecken, till exempel avsändaradress som inte stämmer, länkar som går till en annan adress än den som visas, uppmaningar att agera snabbt, begäran om att "bekräfta" uppgifter och avsaknad av avregistreringslänk.

## Del 11 - Krav, policyer, standarder och roller

92. Regelverk fokuserar på målen för säkerheten, inte på medlen. Organisationerna ska utforma egna kontroller, visa att de uppfyller eller överträffar kraven, dokumentera dem och övervaka och mäta dem över tid.
93. Verksamhetens krav, externa regulatoriska begränsningar och regler som kommer från applikationerna själva.
94. Verksamhetens behov, uppdrag, strategi och storlek samt bransch. Matriser över relationer mellan data och processer och mellan data och roller hjälper till att kartlägga behoven och definiera rollgrupper och behörigheter.
95. Regelverk, krav och berörd data förändras över tid, så en central förteckning gör det möjligt att hålla ordning. Kolumnerna är regelverk (*regulation*), berört ämnesområde (*subject area affected*), länkar till säkerhetspolicyer (*security policy links*) och införda kontroller (*controls implemented*).
96. Bedöm om förteckningen har rätt kolumner och rimliga kopplingar, till exempel GDPR och kunduppgifter, PCI-DSS och kortbetalningar samt bokföringslagen och räkenskapsinformation med krav på arkivering.
97. En beskrivning av ett valt handlingssätt och önskat beteende för att nå vissa mål. För att få mätbar effekt måste policyer gå att granska och faktiskt granskas. En domstol kan se en policy som en del av organisationens försök att följa lagen och om policyn inte har följts kan det få negativa juridiska följder efter ett dataintrång.
98. *Enterprise Security Policy*: övergripande regler för tillträde till lokaler och tillgångar, e-post, behörighetsnivåer efter befattning och rapportering av incidenter. *IT Security Policy*: standarder för katalogstrukturer, lösenordspolicyer och ramverk för identitetshantering. *Data Security Policy*: kategorier för applikationer, databasroller, användargrupper och informationens känslighet. Datasäkerhetspolicyer är mer detaljerade, innehållsspecifika och kräver andra kontroller och procedurer.
99. *Data Governance Council* granskar och godkänner. *Data Management Executive* äger och förvaltar policyn.
100. Om det är krångligare att följa policyn än att låta bli, kommer människor att gå runt den. Policyer ska skydda data utan att kväva användarnas åtkomst.
101. En policy ger riktlinjer för beteende, medan en standard ger detaljerna för hur policyns avsikt uppfylls. Policyn kan säga att lösenord ska vara starka, standarden beskriver vad ett starkt lösenord är och tekniken förhindrar lösenord som inte uppfyller standarden.
102. Det finns över hundra dataspecifika regelverk i världen och de flesta vill uppnå samma sak, så de kan hanteras med samma skyddsåtgärder. Information kan sammanställas så att den blir mer eller mindre känslig och utvecklare behöver veta hur sammanställningar påverkar klassningen så att de kan utforma rapporter och vyer därefter.
103. Behörigheter ges till rollgrupper och därmed till varje medlem i gruppen. Det sparar mycket dubbelarbete jämfört med att ge behörighet till varje enskilt konto.
104. Med flera grupper blir det svårt att förstå vilka behörigheter en användare faktiskt har. Användaruppgifter lagras annars på flera ställen och blir motstridiga, vilket ger problem med dataintegriteten och därmed med åtkomstkontrollen.
105. Som en matris (*grid*) med utgångspunkt i datan, det vill säga konfidentialitet och regelverk. Som en hierarki med utgångspunkt i användaren, där underordnade roller begränsar behörigheterna från överordnade roller.
106. Ett bra svar har en roll per ruta, till exempel allmänhet, administration och rektor i raden *Not Regulated*, marknadsföring, antagning och HR i raden *PII* samt utbildningsledare, lärare och studie- och yrkesvägledare i raden *Educational Records*. Bedöm om rollerna blir mer begränsade ju högre konfidentialiteten är.
107. Exempel på diagram:

    ```mermaid
    flowchart TB
        CSRMGR["Work Unit A (CSR MGR)<br/>CREATE, READ, UPDATE, DELETE"]
        CSR["Work Unit A (CSR)<br/>CREATE, READ, UPDATE"]
        ARMGR["Work Unit A (A/R MGR)<br/>CREATE, READ, UPDATE"]
        AR["Work Unit B (A/R)<br/>READ, UPDATE"]
        FIN["Work Unit C (FINANCE)<br/>READ"]
        A["User A"]
        B["User B"]
        C["User C"]
        D["User D"]
        CSRMGR --> CSR
        ARMGR --> AR
        A --> CSRMGR
        B --> CSR
        C --> ARMGR
        C --> FIN
        D --> AR
    ```

## Del 12 - Riskbedömning, kontroller och efterlevnad

108. Känsligheten hos datan som lagras eller överförs, kraven på skydd och det skydd som finns i dag. Dokumentationen blir ett utgångsläge för kommande bedömningar och kan vara ett krav för regelefterlevnad, till exempel inom EU.
109. Säkerhetsadministratörerna, i samarbete med dataförvaltare och tekniska team. Databassäkerhet är ofta DBA:ns ansvar.
110. Hur användare får och förlorar åtkomst, hur de läggs till och tas bort från roller, hur behörighetsnivåer övervakas, hur begäran om ändrad åtkomst hanteras, hur data klassificeras efter konfidentialitet och regelverk samt hur dataintrång hanteras när de upptäcks.
111. Bedöm om kontrollmålet är konkret och mätbart, till exempel "alla behörigheter för en anställd som slutar ska vara borttagna senast samma dag som anställningen upphör". Procedurerna kan vara att HR automatiskt meddelar IT vid avslut, att ett arbetsflöde dokumenterar varje borttagning och att en månatlig kontroll jämför aktiva konton mot personalregistret.
112. Dataförvaltarna. Dokument och rapporter klassas efter den högsta konfidentialitetsnivån i innehållet och varje sida eller skärm märks i sidhuvud eller sidfot. Omärkta dokument antas vara *for general audiences*. Författare och designers ansvarar för att klassa och märka sina dokument och databaser.
113. Vyer kan begränsa åtkomst till vissa rader utifrån datavärden eller till vissa kolumner med konfidentiella eller reglerade fält. Maskning skyddar data även om den exponeras av misstag och kryptering kan kopplas till behörigheten, så att bara den som har tillgång till nyckeln ser klartext.
114. Regulatorisk risk, risk för upptäckt och återställning, risk kopplad till administrativa uppgifter och revisionsuppgifter samt risken med att förlita sig på otillräckliga inbyggda revisionsverktyg.
115. En administratör kan stänga av loggningen för att dölja bedrägerier. En nätverksbaserad revisionsenhet arbetar i full hastighet med liten påverkan på databasen, fungerar oberoende av DBA:erna och spårar transaktioner i detalj, vilket stöder upptäckt av bedrägerier, utredning och återställning.
116. Att mäta efterlevnaden av behörighetsstandarder och procedurer, säkerställa att alla krav är mätbara och därmed går att revidera, skydda reglerad data i lagring och överföring med standardverktyg och använda eskalering och meddelanden vid misstänkta avvikelser. "Var försiktig" går inte att mäta och därför inte heller att granska.
117. Utan revisionsspår finns inga bevis för att kontrollen har följts. Om policyn säger att användare måste gå en utbildning innan de får tillgång till viss data, måste organisationen kunna visa att varje användare faktiskt har gått den.
118. Att ge ledningen och *Data Governance Council* objektiva bedömningar och praktiska rekommendationer. Revisorn måste vara oberoende av den data och de processer som granskas för att undvika intressekonflikter. Målet är förbättring, inte att hitta fel hos enskilda.
119. Analysera policyer och standarder, analysera procedurer och behörighetsrutiner, bedöma om behörighetsstandarder är tillräckliga, utvärdera eskalering och meddelanden vid avvikelser, granska avtal och överenskommelser med leverantörer, bedöma mognaden i säkerhetsarbetet och rapportera om läget samt rekommendera förändringar.
120. Revision är en stödprocess som objektivt bedömer om hanteringen når sina mål. Själva arbetet med att skydda data måste fortfarande göras av verksamheten.

## Del 13 - Verktyg, tekniker och mått

121. Antivirusprogram skyddar mot virus och behöver uppdateras ofta. HTTPS visar att en webbplats har ett krypterat säkerhetslager. Identitetshantering lagrar inloggningsuppgifter och delar dem med system vid inloggning. IDS larmar och IPS stoppar kända attacker automatiskt. Brandväggar placeras vid organisationens gräns och mer avancerade strukturer behövs för webbservrar. Metadataspårning följer känslig datas rörelser. Maskning och kryptering begränsar spridningen av känslig data.
122. LDAP är ett protokoll för att hantera inloggningsuppgifter i en katalogtjänst. En lösenordshanterare skapar en krypterad fil där användaren lagrar alla lösenord och bara behöver komma ihåg en lång lösenfras.
123. Risken är att utomstående kan dra slutsatser om intern information från metadata. De flesta dataförluster beror dock på att ingen visste att datan var känslig och en erfaren hackare hittar oskyddad känslig data ändå, så dokumentationen ger mycket större nytta än risken.
124. En matris som visar vilka processer eller roller som får skapa (*Create*), läsa (*Read*), uppdatera (*Update*) och ta bort (*Delete*) vilken data. CRUDE lägger till *Execute*, det vill säga rätten att köra en funktion.
125. Bedöm om matrisen följer *least privilege*. Ett rimligt exempel: kunden får skapa, läsa och uppdatera sina egna kunduppgifter och skapa och läsa egna order. Kundtjänst får läsa och uppdatera kunduppgifter och order. Lagerpersonal får läsa order och läsa och uppdatera lagersaldo. Ekonomi får läsa order och betalningar och skapa och uppdatera betalningar. Ingen roll bör ha *Delete* utan särskild motivering.
126. En angripare behöver bara *root*-åtkomst till en enda dator för att lyckas angripa nätverket. Om användare kan skjuta upp uppdateringar förblir sårbarheterna öppna.
127. De skyddar mot att anställda inte känner igen data som känslig. Klassningarna kan användas för att definiera och hantera behörigheter och för att informera utvecklingsteam om risker.
128. Mått visar om skyddsprocesserna fungerar och gör det möjligt att förbättra dem. Ett fåtal mått som går att agera på är lättare att hantera och leder till åtgärder. Utgångsvärdet gör det möjligt att visa förändring över tid.
129. *Security implementation*: till exempel andel datorer med senaste säkerhetsuppdateringar. *Security awareness*: till exempel andel anställda som genomfört säkerhetsutbildning. *Data protection*: till exempel förväntad årlig förlust (*annualized loss expectancy*) eller en granskningsbar förteckning över var känslig data finns. *Security incident*: till exempel antal upptäckta och stoppade intrångsförsök. *Confidential data proliferation*: antal kopior av konfidentiell data.
130. Tidig identifiering styr designen så att säkerheten byggs in i arkitekturen från början i stället för att behöva läggas till i efterhand. Informationen kan också användas vid val av leverantör eller färdig programvara.
131. Sökvillkoret krypteras med samma metod som datan och matchas mot den krypterade datan. Bara den betydligt mindre träffmängden behöver dekrypteras och sökas igenom i klartext.
132. Att rensa metadata, till exempel ändringshistorik och kommentarer, ur dokument innan de delas. Det är särskilt viktigt vid avtal, där dolda kommentarer kan avslöja förhandlingspositioner.
133. Bedöm om måtten är konkreta, mätbara och täcker minst tre grupper, till exempel andel datorer med aktuella uppdateringar enligt systemet för klienthantering (*implementation*), andel medarbetare som klarat årets säkerhetsutbildning enligt lärplattformen (*awareness*), antal rapporterade incidenter per månad enligt incidentregistret (*incident*) och antal kopior av personregister utanför verksamhetssystemen enligt en årlig inventering (*proliferation*).

## Del 14 - Införande, outsourcing, moln och styrning

134. Företagskulturen, riskernas art, hur känslig datan är och vilka system som finns. Införandet bör styras av en strategisk säkerhetsplan och en stödjande arkitektur.
135. Utbildning: obligatorisk utbildning på alla nivåer följd av tester, gärna kopplad till medarbetarsamtal. Konsekventa policyer: lokala policyer som stämmer med de övergripande, med ett "*act local*"-tänkande. Mätning av nyttan: koppla säkerheten till organisationens initiativ och ta med mått i balanserade styrkort. Krav på leverantörer: säkerhetskrav i SLA och outsourcingavtal. Känsla av brådska: betona juridiska, avtalsmässiga och regulatoriska krav. Löpande kommunikation: ett kontinuerligt utbildningsprogram om säkra arbetssätt och aktuella hot, som också visar att ledningen tycker att frågan är viktig.
136. Dataförvaltarna ansvarar oftast för att kategorisera data. Informationssäkerhetsteamet hjälper till med att upprätthålla efterlevnaden och tar fram operativa procedurer utifrån policyer och klassningar.
137. Missnöje hos anställda och kunder och ökad risk för organisationen. Åtgärderna måste utgå från de människor som ska arbeta med datan och väl planerade tekniska åtgärder ska göra säker åtkomst enklare.
138. För att avgöra om den innehåller reglerad information. Det kräver metadata om konfidentialitet och regulatoriska klassningar och att behörigheterna själva hanteras.
139. Organisationen kan lämna över arbetet till en leverantör men behåller alltid ansvaret för datan. Om leverantören orsakar ett dataintrång är det fortfarande organisationen som står till svars.
140. Arkitekturen och ägandet av IT, inklusive datasäkerhetsarkitekturen, bör behållas internt. Leverantören kan ta ansvar för att genomföra arkitekturen.
141. SLA, ansvarsbegränsningar i avtalet, rätt till revision, tydliga följder vid avtalsbrott, täta säkerhetsrapporter från leverantören, oberoende övervakning av leverantörens system, täta och grundliga säkerhetsrevisioner, löpande kommunikation och medvetenhet om skillnader i avtalsrätt om leverantören finns i ett annat land.
142. CRUD-matriser kartlägger ansvaret för data tvärs över processer, applikationer, roller och organisationer och gör det möjligt att följa datans ursprung och *chain of custody*. RACI-matriser klargör roller, åtskillnad mellan uppgifter och ansvar, inklusive skyldigheter för datasäkerhet. Båda kan ingå i avtalen.
143. Affärspartner kan använda molntjänster och då hamnar organisationens data i molnet ändå. Frågor om delat ansvar, till exempel vem som ansvarar för brandväggen och vem som styr åtkomsten till servrarna, påverkar datasäkerheten direkt.
144. Bedöm om frågorna handlar om ansvarsfördelning, till exempel var datan lagras geografiskt, vem som ansvarar för säkerhetskopior och återställning, vem som hanterar användarkonton och behörigheter, hur och när skolan meddelas vid incidenter, om skolan har rätt till revision, vad som händer med datan när avtalet upphör och vilka underleverantörer som får tillgång till datan.
145. Den del av företagsarkitekturen som beskriver hur datasäkerhet genomförs för att uppfylla affärsregler och externa regelverk. Den påverkar verktyg, krypteringsstandarder, riktlinjer för extern åtkomst, protokoll för överföring, dokumentationskrav, standarder för fjärråtkomst och rutiner för incidentrapportering. Den är särskilt viktig för integration mellan interna system och verksamhetsdelar, mellan organisationen och externa partner samt mellan organisationen och tillsynsmyndigheter.

## Del 15 - Fördjupning och diskussion

146. Ett bra svar beskriver ett konkret exempel, till exempel delade lösenord på lappar eller känsliga filer som skickas via privat e-post och kopplar det till *Goldilocks principle* och kapitlets påstående att det ska vara lättare att följa policyn än att bryta mot den. Förslaget bör göra den säkra vägen till den enkla vägen.
147. Ett bra svar konstaterar att grunderna håller: klassificering, *least privilege*, de fyra A:na, maskning och revision. Det som behöver kompletteras är till exempel GDPR i stället för EU:s dataskyddsdirektiv, NIS2, utpressningsprogram och vikten av säkerhetskopior som inte går att ändra, molntjänster och delat ansvar, nya råd om lösenord och flerfaktorsautentisering samt risker med att mata in känslig data i AI-tjänster.
148. Ett bra svar förklarar att *zero trust* bygger vidare på kapitlets konstaterande att brandväggen inte räcker och att varje dator behöver ett eget skydd. I stället för en tydlig perimeter verifieras varje användare, enhet och förfrågan och *least privilege* tillämpas konsekvent. Brandväggar och DMZ finns kvar men är inte längre det huvudsakliga skyddet.
149. Ett bra svar nyanserar påståendet: människor gör misstag men kan också upptäcka och rapportera avvikelser. Organisationen kan bidra genom utbildning, tydliga och enkla rutiner, en kultur där det är tryggt att rapportera misstag och tekniska lösningar som gör det svårt att göra fel.
150. Ett bra svar förklarar att datasäkerhet skyddar data, datastyrning bestämmer hur beslut om data fattas och dataetik handlar om vad som är rätt att göra med data. En organisation kan ha mycket bra skydd men ändå samla in för mycket data eller använda den på ett sätt som skadar individer, till exempel genom övervakning eller diskriminerande profilering. Säkerhet är nödvändigt men inte tillräckligt för etisk datahantering.
