# Elplan för värmepumpen

## Läs detta först

Värmepumpen behöver en 3-fasmatning på 16 A, ett elskåp delat av en mellanvägg av plåt i en 400 V-halva och en 24 V-halva, och en liten säkerhetskrets på 24 V som kan stoppa kompressorn och starta fläkten utan någon programvara.

- **CE.** En hemmabyggd värmepump är din egen "maskin". Du ansvarar för att den är säker. Spara den här planen, provresultaten och delarnas datablad som din tekniska dokumentation.
- **R290-regel 1: inga gnistor inne i propanlådan.** Bara detta får sitta där: kompressorn (med kopplingslådan stängd med sin packning), EEV-spolen, tryckgivare, temperaturgivare, och pressostater och hetgastermostat med *täta* kontakter. Inga reläer, plintar, kontakter som går att dra isär, stickproppar eller brytare med öppna kontakter.
- **R290-regel 2: vid fel ska fläkten gå.** Om styrskåpet blir strömlöst, ESP32:an kraschar eller en säkerhetsbrytare löser ut startar frånluftsfläkten av sig själv (avsnittet "Säkerhetskedja").
- **R290-regel 3: all metall jordas**, även varje avtagbar panel, så att statisk elektricitet inte kan byggas upp och ge gnistor.
- **Arbeta aldrig inne i lådan med strömmen på.** Lås arbetsbrytaren i frånläge och kör fläkten i 5 minuter först.

**Kopplingsscheman:** de ritade bladen (kraft, säkerhetskedja, styrningens in-/utgångar, fältutrustning) med plint- och kabelnummer, plus kontrollen av spänningsfall och signaler, finns i [wiring/](wiring/README.md). En PDF för utskrift är [wiring/wiring-diagrams.pdf](wiring/wiring-diagrams.pdf).

## Översikt

Kraften kommer in i elskåpets 400 V-halva, 24 V-halvan talar om vad den ska göra, och bara givar- och motorkablar går in i propanlådan. Skåpet sitter utanför lådan, mellan tanken och värmepumpen, med underkanten högre än lådans överkant (propan är tyngre än luft och sjunker).

| Var | Vad som finns där | Spänning |
| --- | --- | --- |
| Elskåp, 400 V-halvan (modul 4) | Låsbar huvudbrytare i dörren, dvärgbrytare, jordfelsbrytare, kompressorkontaktor K1, elpatronkontaktorer K2a–K2c (en per element på 2 kW), fläktkontaktor KF, omriktaren Coolvert, energimätare, jordskena | 400 V / 230 V |
| Elskåp, 24 V-halvan (modul 4) | NORVI ESP32, EEV-regulatorn Sanhua SEC611-R6 med superkondensatorn SP02, 24 V DC-nätaggregat, 24 V AC-transformator (ventilställdon), driftrelä KR, plintrader | 24 V (230 V bara på nätaggregatets ingångsplintar) |
| Propanlådan (modul 1) | Kompressor, EEV-spole, 2 tryckgivare, 3–4 temperaturgivare, HP-pressostat, LP-pressostat, hetgastermostat | 400 V motorkabel, resten 5–24 V |
| Hydronik (modul 2, ovanpå) | Köldbärarpump, värmebärarpump, växelventil för varmvatten (tankens topp eller mitt), vattentemperaturgivare | 230 V + PWM / 24 V |
| Ackumulatortank (modul 3) och radiatorsidan bredvid | Elpatron, dess termostat och överhettningsskydd, tre tankgivare; radiatorpump, radiatorshuntens ställdon, poolventilens ställdon, givare på shuntens framledning | 400 V + 230 V + 24 V |
| Ventilation (modul 6): ejektorfläkt (utomhus) och läckagesensor (i lådan) | Vanlig 230 V-fläkt utomhus som blåser ren luft genom ett munstycke som suger lådan tom (fläkten rör aldrig lådans luft); flödesvakt över en strypfläns i lådans eget friskluftsintag; infraröd propansensor Winsen ZRT510E-R290 lågt inne i lådan, på en egen RS485-ledning till ESP32 | 230 V + 24 V + 5 V |
| Utedel (modul 5) | Förbikopplingsventil på köldbärarbenet, lufttemperaturgivare | 24 V |

Kablar mellan modulerna går i kabelränna eller rör, aldrig genom lådan på väg någon annanstans.

## Ett elskåp

All el sitter i ett stålskåp, cirka 600 B × 800 H × 250 D mm (800 brett får inte plats mellan tank och värmepump), delat av en jordad mellanvägg av stål i en 400 V-halva (cirka 332 mm bred, till vänster, närmast tanken) och en 24 V-halva (cirka 262 mm bred, till höger, närmast värmepumpen). Omriktarens kylflänsar sticker ut genom bakväggen, så det mesta av dess värme kommer aldrig in i skåpet och skåpet kan vara tätt utan fläkt.

| | 400 V-halvan (cirka 332 mm bred) | 24 V-halvan (cirka 262 mm bred) |
| --- | --- | --- |
| Överst | Omriktaren Coolvert, kylflänsar genom bakväggen | NORVI ESP32, Sanhua SEC611-R6 + SP02 |
| DIN-skenor i mitten (två, cirka 20 moduler ryms inte på en skena på 332 mm) | Jordfelsbrytare typ A, dvärgbrytare, personskyddsbrytare, energimätare | 24 V DC-aggregat, 24 V AC-transformator, 24→5 V-omvandlare, säkringar, relä KR |
| Nedersta DIN-skenan | K1, KF (45 mm var), K2a–K2c (modulkontaktorer, 36 mm var), 400 V-plintar, jordskena | Signalplintar (numrerade, en rad per kabel) |
| Dörr | Låsbar huvudbrytare Q0, förreglad med dörren | Fönster eller inget |
| Flänsplåt i botten | W01–W06 (matning, motor, elpatron, pumpar, fläkt) | W09–W21 (Modbus, säkerhetskedja, givare, PWM, ventiler) |

- **Mellanväggen** är en 1,5–2 mm förzinkad stålplåt bockad till ett L, skruvad i montageplåten, i full höjd, jordad. 24 V-ledarna till K1, K2a–K2c, KF, omriktarens STO-/DI1-/reläplintar och Modbus-paret går genom en genomföring i den, buntade och fastbundna, aldrig lösa intill 400 V-delar.
- **Skilda kabelgenomföringar:** varje halva har en egen flänsplåt i skåpets botten, så att motor- och kraftkablar aldrig går förbi signalplintar.
- **Placering:** på vänster vägg (väggen mot tankrummet), strax framför värmepumpens framkant, 150 mm från väggen, med underkanten 38 mm ovanför lådans överkant (flyttat dit 24 dec 2026; utrymmet bredvid värmepumpen var för litet). Montera det inte lägre: underkanten måste ligga ovanför lådans överkant, eftersom läckt propan sjunker.
- **Kablar till lådan:** kablarna lämnar skåpets botten nedåt, går tvärs över till värmepumpen och in i lådans flänsplåt på vänster sida. Sätt den flänsplåten minst 150 mm under skåpets botten, så att den skärmade motorkabeln (cirka 10 mm tjock) kan göra en mjuk U-böj i stället för ett skarpt veck.
- **Håll motor- och signalkablar isär** (minst 100 mm), och låt dem korsas i rät vinkel där de måste korsas. Båda är skärmade och sträckorna är cirka 3 m, så det räcker.

### Kylning

Coolvert förlorar cirka 234 W vid sina fulla 5,5 kW (Inverteks siffra vid 10 kHz switchfrekvens); vid den här kompressorns topp på 4,5 kW är det ungefär 200 W, och cirka 80 W vid typisk dellast. Nästan allt går ut genom kylflänsarna på utsidan.

- **Omriktarens kylfläns genom bakväggen.** "H"-versionen (heatsink) av Coolvert är gjord för detta: dess baksida är IP55 och tätar mot plåten med egen packning. Ta upp hålet i montageplåten och bakväggen efter Inverteks ritning för genomföringsmontage av frame 2; gissa inte.
- **Luftkanal bakom skåpet.** Ställ skåpet 150 mm från väggen på två lodräta montageskenor, öppet upptill och nertill, så att varm luft stiger från flänsarna som i en skorsten. Håll flänsarna lodräta.
- **Liten 24 V-fläkt på flänsarna, utanför skåpet.** Inverteks guide ger inget värde för egenkonvektion på den bara kylflänsen (den kyls normalt av en utedels fläkt) och begär ett värmeprov. Sätt en 120 mm 24 V DC-fläkt längst ner i luftkanalen, som blåser uppåt över flänsarna. ESP32:an slår på den över 55 °C på kylflänsen (omriktaren rapporterar det över Modbus) och av under 45 °C. Om den går sönder sänker omriktaren sitt varvtal och löser sedan ut på övertemperatur, så inget skadas.
- **Ingen fläkt i själva skåpet.** Det som är kvar inuti (omriktarens elektronik, nätaggregat, ESP32, kontaktorspolar) är cirka 60–80 W. Ett stängt stålskåp i den här storleken gör sig av med det med ungefär 10 K uppvärmning, alltså 30 °C inuti i ett rum på 20 °C. Ett tätt skåp är också säkrare nära R290: en filterfläkt skulle dra in rumsluft, och eventuell läckt propan, förbi kontaktorer och reläer. Sätt en DS18B20 i 24 V-halvan; lägg till en filterfläkt senare bara om den visar över 40 °C.

## Kraft: en matning, tre grupper

En 3-fasmatning på 16 A från husets elcentral matar en liten undercentral i skåpets 400 V-halva med tre avsäkrade grupper. Kompressorn drar högst cirka 4,5 kW (varmvatten vid 120 rps) och elpatronen 6 kW, så båda samtidigt skulle kräva cirka 19 A per fas; ESP32:an slår därför bara på elpatronen när kompressorn står still eller går under 60 rps (cirka 12 A per fas totalt). Om elcentralen har plats för en 20 A-grupp, använd den och hoppa över begränsningen.

| Grupp | Matar | Skydd (400 V-halvan) | Kabel |
| --- | --- | --- | --- |
| 0. Matning | Hela värmepumpen | Säkring i husets elcentral 3×16 A (gG eller C-karakteristik), låsbar huvudbrytare Q0 i skåpsdörren (förreglad med dörren) | 5G2.5, Cu |
| 1. Kompressor | Omriktaren Coolvert → kompressor | Dvärgbrytare 3-polig C16 (kontrollera tabellen i omriktarens manual, avsnitt 7.2, den kan kräva mer), ingen jordfelsbrytare (se nedan), kontaktor K1 | In: 4G2.5 inne i skåpet. Ut: skärmad 4G1.5 till kompressorn, ≤ 10 m |
| 2. Elpatron | 6 kW, 3 × 2 kW element, kopplas ett och ett (0/2/4/6 kW) för solöverskott | Dvärgbrytare 3-polig C10, jordfelsbrytare typ A 30 mA (4-polig om elementen behöver N), tre 2-poliga kontaktorer K2a/K2b/K2c (AC-1 ≥ 20 A), överhettningsskydd i deras gemensamma spolmatning | 5G1.5 värmetålig till tanken (4G1.5 om elementen är för 400 V) |
| 3. 230 V hjälputrustning | Köldbärarpump, värmebärarpump, radiatorpump, kylpump, frånluftsfläkt, utedelens fläkt, 24 V-aggregat | Personskyddsbrytare 1-polig+N C10 typ A 30 mA | 3G1.5 var |

- **Ingen jordfelsbrytare på kompressorgruppen.** Svenska regler (SS 436 40 00, utgåva 4) kräver 30 mA jordfelsbrytare för belysning, allmänna uttag och utomhusuttag upp till 32 A i bostäder. En fast ansluten maskin på egen grupp finns inte på den listan, så dvärgbrytaren och en bra jord ger det skydd som krävs. Inverteks guide säger bara att *om* en jordfelsbrytare används måste den vara typ B (känslig för likström) med tidsfördröjning, en per omriktare. NIBE:s installatörsmanual för inverterbergvärmepumpen F1255 gör likadant: en dvärgbrytare med C-karakteristik, och en separat jordfelsbrytare bara om byggnaden redan har en, utan att typen anges. Därför är typ B-brytaren utelämnad.
 - **Se upp med husets elcentral.** Omriktaren kan läcka jämn likström till jord, vilket kan blända en vanlig jordfelsbrytare typ A så att den inte löser ut vid ett verkligt fel. 16 A-matningen måste därför komma från en säkring i elcentralen som **inte** sitter bakom en gemensam jordfelsbrytare typ A. Om hela huset sitter bakom en jordfelsbrytare, mata värmepumpen från före den, eller sätt in typ B ändå.
 - **Mät jordslingan.** Utan jordfelsbrytare måste ett fel brytas av enbart dvärgbrytaren C16. Det kräver en slingimpedans vid omriktarens plintar under cirka 1,4 Ω (C16 löser ut vid 160 A inom 0,4 s vid 230 V). Mät den vid driftsättning; om den är högre behövs en jordfelsbrytare.
 - **Om du någon gång lägger till en** (till exempel om elcentralen tvingar fram det): typ B, 4-polig, 25 A, **300 mA tidsfördröjd** (märkt S). 30 mA krävs inte här och löser troligen ut på omriktarens normala läckström, som är över 3,5 mA.
- **Läckström till jord över 3,5 mA** innebär att omriktarens skyddsjord måste vara antingen 10 mm² koppar eller två separata PE-ledare (IEC 61800-5-1). Det enkla sättet: dra en andra gröngul 2,5 mm² bredvid matningen och anslut båda till jordskenan.
- **K1 är dragen så länge värmepumpen är frisk.** Den används inte för att starta och stoppa kompressorn; det gör omriktaren. K1 faller bara när en säkerhetsbrytare löser ut, vilket också bryter omriktarens nätmatning. Så slipper omriktarens nätmatning kopplas flera gånger i timmen.
- **Energimätare (tillval, rekommenderas):** en 3-fas Modbus-mätare (t.ex. Eastron SDM630-Modbus) på grupp 1 ger kompressorns verkliga effekt, så att Home Assistant kan visa verklig COP.
- **EMC för omriktaren:** håll motorkabeln skärmad, kläm skärmen 360° i båda ändar (EMC-förskruvning vid lådan, klämma vid omriktaren), håll den under 10 m och minst 200 mm från signalkablar.

Ritningen nedan visar samma sak med en linje per krets.

Ritat på [blad 1 · Kraft](wiring/sheet-1-power.svg).

## Tanken: ackumulatortank med radiatorvatten (ändrat 26 dec 2026)

Tanken är en **ackumulatortank** full med radiatorvatten, samma vatten som i radiatorerna, 500–700 liter (vanligaste storleken). Tappvarmvattnet görs i en värmeväxlare inuti (en slinga av rostfritt eller koppar som tappvattnet rinner genom). Tanken är ett stort värmebatteri: värmepumpen, elpatronen och solöverskott laddar den, och tappvattnet, radiatorerna och poolen hämtar värme ur den. Det ersätter den tidigare "slingtanken" (tappvatten i tanken, värmepumpens vatten i en slinga), och varje regel nedan är skriven för ackumulatortanken.

**Tre lager, så att de billiga jobben håller låg temperatur.** Varmt vatten stannar i toppen och svalt i botten, så länge vattnet går in och ut på rätt höjd:

- **Toppen (tappvatten):** hålls på cirka 52–57 °C, eftersom tappvattenväxlaren sitter i den övre delen.
- **Mitten (värme och pool):** bara så varm som radiatorerna eller poolen behöver, till exempel 35–45 °C på vintern och cirka 34 °C för poolen på sommaren.
- **Botten:** returvatten från radiatorerna och poolen, och det svala flödet tillbaka till värmepumpen.

**Så laddar värmepumpen den.** Varmvattenventilen sitter kvar där den är, men dess två portar går nu till två höjder i samma tank:

- **Varmvattenladdning (port A, tankens topp):** när toppgivaren är under cirka 50 °C. Pumpen går långsamt, så vattnet kommer svalt från botten och går in varmt i toppen. Kompressorn går som förut (65–80 rps, saktar ner och stoppar vid 57 °C på toppgivaren). Värmepumpen värmer tankvattnet direkt i stället för via en slinga, så den behöver inte längre de extra 5–8 K som en slinga krävde. Tappvattnet kommer ut ur den inbyggda växlaren några grader under tankens topp: cirka 52–55 °C vid 57 °C.
- **Laddning för värme eller pool (port B, tankens mitt):** när mittgivaren är under vad radiatorerna eller poolen behöver, plus cirka 2 K. Då arbetar värmepumpen vid radiatortemperatur (pool: cirka 34–36 °C), aldrig vid 57 °C. Jämfört med att skicka vattnet direkt till radiatorerna kostar vägen via tanken cirka 1–2 K, vilket är cirka 3–5 % av COP. I gengäld får kompressorn långa, jämna gångtider (15-minutersgränsen blir lätt), och värme som elpatronen eller solen lagrat når radiatorerna och poolen.
- **Aldrig på en varm tank:** ESP32:an startar ingen laddning när tankens botten (värmepumpens retur) är över 45 °C, och ingen varmvattenladdning när toppen är över 52 °C. En tank som lyfts av solen eller billig el förbrukas först. Det ersätter den gamla "slinggivaren" på 52 °C.
- **En backventil i värmepumpens retur från tanken** hindrar varmt tankvatten från att självcirkulera baklänges genom värmepumpen när den står still.

**Så hämtar radiatorerna och poolen värme: en shunt vid tanken.** En 3-vägs blandningsventil (radiatorshunten) med egen pump tar vatten från tankens mitt och blandar det med radiatorernas returvatten ner till den temperatur värmekurvan begär. Efter shunten skickar poolventilen vattnet antingen till radiatorerna (viloläge) eller till de befintliga poolrören och poolens värmeväxlare. Shunten sköter alltså nedblandningen för båda. När solen har gjort tanken varm öppnar shunten helt enkelt mindre.

- **Återanvänd först:** den gamla värmepumpens värmebärarpump (om den går att ta loss, som köldbärarpumpen) och dess gamla shuntventil för Kurva 2, om det är en vanlig 3-vägsventil som tar ett 24 V-ställdon. Annars en ESBE VRG131 DN25 med 24 V-ställdonet ARA643 och en ny pump.
- **Övre gränser:** shunten skickar aldrig mer än 55 °C till radiatorerna (en egen givare på shuntens framledning kontrollerar det; över 60 °C stänger shunten och ett larm går till Home Assistant). I poolläge är gränsen 38 °C, som förut.
- **Värmepumpens egen pump (ALPHA2 GO)** flyttar bara vatten mellan värmepumpen och tanken. Radiatorpumpen flyttar vatten mellan tanken och radiatorerna eller poolen. De två kretsarna möts bara inne i tanken.

**Hur mycket värme tanken rymmer.** Vatten lagrar 1,16 kWh per 1 000 liter och grad.

| Tank | Topp 57 → 75 °C (bara sol, översta tredjedelen) | Hela tanken 35 → 75 °C (sol eller billig el) |
| --- | --- | --- |
| 500 L | cirka 3,5 kWh | cirka 23 kWh |
| 700 L | cirka 5 kWh | cirka 33 kWh |

**Laddningstider:** elpatronen på 6 kW behöver cirka 4 timmar (500 L) eller 5,5 timmar (700 L) för att lyfta hela tanken från 35 till 75 °C, så en lång solig eftermiddag fyller en 500 L-tank men sällan en på 700 L. En varmvattenladdning av översta tredjedelen (45 → 57 °C, cirka 2,3 / 3,3 kWh) tar cirka 17 / 25 minuter för värmepumpen på 8 kW. Tomgångsförlusterna är cirka 2–3 kWh per dygn för en välisolerad tank på 500–700 L: värme till huset på vintern, till största delen förlorat på sommaren.

**Storlek i rummet:** en 700 L-tank är vanligtvis cirka Ø 0,8–0,9 m × 1,9–2,0 m, 830 kg full. Dess resningshöjd (diagonalen när den reses) är cirka 2,1–2,2 m, lika mycket som en låg takhöjd på 2,2 m, så kontrollera resningshöjden på databladet före köp (många har avtagbar isolering, vilket ger cirka 10 cm). En 500 L-tank (cirka Ø 0,7 × 1,8 m, 600 kg full) reses lätt. Kontrollera också att golvet bär vikten på tankens lilla yta.

Siffran för hela tanken gäller bara om elpatronen sitter lågt i tanken, eftersom en elpatron bara värmer vattnet ovanför sig. Ett lågt element är därför bättre för lagring, och värmepumpens varmvattenladdning håller ändå toppen varm för tappvattnet.

**Krav på tanken (inte köpt än):** sidan för radiatorvatten klassad för minst 90 °C (så att överhettningsskyddet på 90 °C skyddar den), vanligtvis 3 bar, med en säkerhetsventil på 2,5–3 bar; tappvattenväxlaren klassad för 9–10 bar med egen säkerhetsventil på 9 bar på kallvattnet in. En tappvattenslinga är bättre än tank-i-tank, eftersom den bara rymmer några liter tappvatten (mindre legionellarisk, vilket spelar roll med stopp vid 57 °C). Anslutningar som behövs: topp, mitt och botten för värmepumpen (3), mitt och botten för radiatorshunten (2, kan dela med värmepumpen via T-rör), tappvatten kallt in och varmt ut, elpatronmuff (låg) och tre dykfickor för givare (topp, mitt, botten).

**Expansionskärl:** värmekretsen innehåller nu också tanken. Uppvärmda från 10 till 90 °C ökar 500 liter med cirka 18 liter och 700 liter med cirka 25 liter. Det kräver cirka 50 liter expansionskärl för en 500 L-tank och cirka 70 liter för 700 L, plus vad radiatorerna behöver i dag. Stycklistans tråd kontrollerar storleken.

## Solöverskott till ackumulatortanken (tillagt 24 dec 2026)

Elpatronen fungerar också som dumplast för överskott från solcellerna: när huset har tagit det den behöver och solbatterierna är fulla värmer den extra elen ackumulatortanken upp till cirka 75 °C i stället för att gå till spillo eller säljas billigt. Eftersom tanken innehåller radiatorvatten når värmen även radiatorerna och, via shunten, poolen. Värmepumpens normala stopp vid 57 °C (tankens topp) är oförändrat.

**Vem bestämmer:** en separat energistyrning i huset (inte en del av det här projektet) som kopplar in "flexibla laster" när det finns solöverskott eller negativt elpris, en i taget och med säkringsvakt mot huvudsäkringen. Elpatronen blir tre sådana laster. Allt detta är hittills bara en konstruktion.

- **Tre flexibla laster på 2 kW var** ("DHW heater L1", "L2", "L3"), solläge, alla månader, först i energistyrningens lista, före poolens luftvärmepump och poolläget. Det ger 0, 2, 4 eller 6 kW i steg. **Räkna med korta provtillslag** på cirka en minut på K2a–K2c under molniga dagar, normalt högst ett prov per 15 minuter; det klarar AC-1-kontaktorer på en resistiv last utan problem.
- **Så kommer kommandot hit:** energistyrningen styr redan Shelly-enheter över nätverket (`/rpc/Switch.Set?id=0&on=true`). Värmepumpens ESP32 svarar på samma anrop, så för energistyrningen ser den ut som en Shelly, och den kopplar själv K2a–K2c. Två små ändringar behövs i energistyrningens firmware (inte gjorda än; det repot rörs inte här): ett brytarnummer per last (id 0, 1, 2), eftersom varje Shelly-last i dag använder id 0; och att varje lasts läge skickas om vid varje avläsning var 30 s i stället för bara vid ändringar, så att värmepumpen vet att energistyrningen lever.

**Vad värmepumpens ESP32 gör med en begäran** (den upprätthåller själv varje gräns, vad den än blir tillsagd):

1. **Elpatronens steg på ledig sol, vid alla tanktemperaturer upp till solstoppet.** Medan steg är begärda startar ESP32:an ingen varmvattenladdning med kompressorn för solens skull (det skulle använda mindre av den sol som inte kan säljas, just de timmar den är ledig). Den normala varmvattenladdningen startar fortfarande när tanken blir för sval, som utan sol, och kompressorn kör aldrig till 57 °C bara för ett prov på 1 minut.
2. **Upp till cirka 75 °C**, med så många steg som begärs; mellan radiatortemperaturen och 75 °C är hela tanken lagret (se tabellen ovan: cirka 23 kWh i 500 L, 33 kWh i 700 L, med låg elpatron). Om poolen är öppen och begär värme går värmen vidare till poolen genom shunten, så tanken når kanske aldrig 75 °C.
3. **Reserv som förut.** Elpatronens gamla uppgift (varmvatten när värmepumpen är stoppad eller har fel, och den enstaka höjningen till 65 °C efter lång frånvaro) är oförändrad och behöver inte energistyrningen.

- **Begäran går ut:** inget kommando från energistyrningen på 2 minuter = alla solsteg av.
- **Matningens gräns gäller:** inga elpatronsteg medan kompressorn går över 60 rps, som förut (16 A-matningen klarar inte båda på full effekt). Husets huvudsäkring på 25 A är energistyrningens säkringsvakts uppgift.
- **Solstopp:** alla steg av vid 75 °C på tankens toppgivare (ställbart 65–80 °C, men aldrig över tankens klassning minus 10 K).
- **Värmepumpen laddar aldrig en varm tank:** ingen laddning när tankens botten är över 45 °C, och ingen varmvattenladdning när toppen är över 52 °C (se "Tanken" ovan). Annars skulle kondensorn behöva arbeta vid 65–80 °C, långt över vad kompressorn klarar, och lösa ut på högt tryck eller hetgastemperatur.
- **Finare steg senare, om det önskas:** ett element kan få ett halvledarrelä med pulspaketstyrning och 0–10 V-ingång (0–2 kW steglöst). Inte planerat nu.

**Hårdkopplade gränser, om energistyrningen eller ESP32:an slutar fungera**

- **Elpatronens egen termostat**, ställd på cirka 75–80 °C, sitter i varje elements matning inne i elpatronens huvud, så inte ens en kontaktor som fastnat i slutet läge kan värma förbi den.
- **Överhettningsskyddet** (manuell återställning, cirka 90 °C) bryter den gemensamma 24 V-matningen till alla tre kontaktorspolarna (W21), som för K2 tidigare. Ett skydd som bara bryter spolarna förutsätter att kontaktorerna öppnar, så välj helst en elpatron vars skydd också bryter strömmen till elementen direkt (en "dubbel" termostat med inbyggd begränsare, vanligt på svenska elpatroner).
- **Säkerhetsventiler:** 2,5–3 bar på tankens värmesida, 9 bar på kallvattnet in till tappvattenväxlaren, och tanken klassad för minst 90 °C (se "Tanken" ovan). En temperaturstyrd säkerhetsventil på värmesidan (öppnar vid cirka 90–95 °C) är ett billigt tillägg när tanken ofta går så här varm.

**Skållningsskydd.** Tappvattnet kommer ut ur den inbyggda växlaren bara några grader under tankens topp, så vid 75 °C kommer det ut med cirka 70 °C, vilket skållar på ungefär en sekund. Därför står den termostatiska blandningsventilen på varmvattnet ut kvar: ställd på 55–58 °C får kranarna aldrig mer än så; Boverkets byggregler (BBR 6:625) begränsar tappvarmvatten till 60 °C. Den gör också att den lagrade värmen räcker längre, eftersom det varma vattnet blandas ner med kallt. Exempel: ESBE VTA 322 eller VTA 522 (35–60 °C), DN20. Radiatorerna skyddas på samma sätt av shuntens gräns på 55 °C.

**Är stoppen vid 57 °C och 75 °C fortfarande vettiga?** Ja. 57 °C i toppen ger 52–55 °C tappvatten, vilket är vad kompressorn når vid lågt varvtal; med en tappvattenslinga byts de få litrarna tappvatten i den varje gång en kran öppnas. 75 °C lämnar 15 K till överhettningsskyddet på 90 °C och begränsar kalkavlagring i växlaren. **Bonus mot legionella:** soliga dagar lyfter tanken över 65 °C regelbundet på sommaren, utan extra kostnad.

## Poolvärme genom värmeväxlaren (tillagt 24 dec 2026)

I dag värmer den gamla värmepumpen poolen genom en plattvärmeväxlare på sin andra värmekrets (kurva 2), och poolen har också en egen luftvärmepump (cirka 1,9 kW, styrd av energistyrningen). Den nya värmepumpen tar över värmeväxlaren. Den är **andrahandsvalet** för poolen: poolens luftvärmepump går först, eftersom den tar värmen från luften och skonar borrhålet.

**Hydronik:** poolrören från pannrummet till poolens värmeväxlare finns redan (matas i dag av den gamla värmepumpens shunt för Kurva 2) och återanvänds; ingen ny rördragning. Värmeväxlaren hänger på väggen ovanför poolpumpen. Poolen värms med samma vatten som radiatorerna, så med ackumulatortanken blir poolen helt enkelt en andra användare av radiatorshunten:

- **Poolventilen sitter på radiatorernas framledning efter shunten, vid tanken, där de befintliga poolrören grenar av.** Den väljer "radiatorer" eller "pool". Viloläget är "radiatorer", så att husvärmen fungerar även om ställdonet dör. Poolens retur går tillbaka till tankens botten tillsammans med radiatorreturen.

Poolkretsen innehåller bara radiatorvatten, genom den befintliga värmeväxlaren, aldrig tappvatten. Den gamla värmepumpens gamla shuntventil för Kurva 2 kan bli radiatorshunt om den passar (se "Tanken"); dess gamla poolpump behövs då inte, eftersom radiatorpumpen flyttar vattnet. Poolsidan behåller poolens befintliga filterpump. Flödesvakten och båda poolgivarna sitter vid värmeväxlaren, på dess rör.

**Poolläge, kört av värmepumpens ESP32**

- **Låg temperatur:** shunten blandar poolflödet till poolvatten + 6 K, högst 38 °C. Med poolen på 26–28 °C är det cirka 33–34 °C. När värmepumpen gör jobbet laddar den tankens mitt till cirka 2 K över det (cirka 35–36 °C), det lättaste arbete den någonsin får: COP cirka 5 eller bättre vid lågt varvtal (cirka 30–45 rps, 1,2–2 kW el). Tankens topp förblir varm för tappvattnet.
- **Prioritet:** varmvatten först (laddningen av tankens topp till 57 °C vinner alltid), sedan husvärme när värmekurvan begär det, sedan poolen. På sommaren behöver huset ingen värme, så poolen kommer i praktiken direkt efter varmvattnet.
- **Förreglingar:**
 - Poolens filterpump måste gå, bekräftat av en flödesvakt på växlarens poolsida. Bara ett värde i programvaran räcker inte, eftersom uppvärmning av en stillastående växlare bara löser ut högtrycksgränsen. Filterpumpen styrs i dag av Home Assistant (Shelly Pro 3, automation för billig el), så när poolläge önskas ber ESP32:an först Home Assistant att köra den (på samma sätt som den gamla värmepumpens poolboost tvingar igång pumpen i dag). Den vrider ventilen till poolen först när flödesvakten har visat flöde i 30 s. Om flödet upphör under poolläge går ventilen tillbaka till husvärme inom några sekunder och kompressorn saktar ner eller stoppar.
 - Poolens börvärde är nått. Home Assistants befintliga hjälpvärde "Pool temp target" skickar det till ESP32:an, med 27 °C som standard om inget tas emot och en fast gräns på 32 °C.
 - Primärretur över 40 °C betyder att poolsidan har stannat, så poolläget avbryts och ett larm ges.
- **När det går:**
 - **Normalt:** när Home Assistants poolboost är på och poolens luftvärmepump är av eller inte hinner med, till exempel vid svalt väder när dess effekt sjunker.
 - **På ledig solel:** som en flexibel last i energistyrningen ("Pool via heat pump", 2 kW, maj–september, brytar-id 3 på värmepumpens ESP32, anrop i Shelly-stil som för elpatronens steg, skickas om var 30 s; reserverat i energistyrningens mall, avstängt tills värmepumpen finns). På betyder "ledig sol finns, värm poolen om du kan". Energistyrningen lägger den efter elpatronens steg och poolens luftvärmepump. Poolen kan alltid ta emot värme, så den är sista mottagaren för ledig sol.
 - **Poolen över sitt börvärde, som sista mottagare (brytar-id 4):** energistyrningen skickar detta bara när inget får säljas och det fortfarande finns ledig sol, efter elpatronens steg, poolens luftvärmepump och id 3, året om. Det höjer poolens börvärde upp till den fasta gränsen på 32 °C, med alla andra poolvillkor oförändrade (flödesvakt, returgräns 40 °C, köldbärargränser). Om poolen inte kan ta emot det (poolpumpen av eller stängd för vintern, redan på 32 °C, för kall köldbärare) ignorerar ESP32:an det och panelerna stryps. Id 3 stoppar fortfarande vid det normala börvärdet, eftersom den solen kan säljas i stället.
 - **Korta prov:** energistyrningen provar laster i ungefär en minut, så kompressorn startar först när begäran har legat i 10 minuter, och går sedan minst sina 15 minuter.
- **Både pool och elpatron begärda:** elpatronen värmer tanken, och shunten skickar värmen vidare till poolen. Kompressorn hjälper bara till medan tankens botten är under 45 °C, och håller sig under 60 rps i poolläge, så matningens regel tillåter båda.
- **Hur mycket el poolen kan svälja (negativa priser, inget får säljas):** elpatron 6 kW + poolens luftvärmepump 1,9 kW + kompressor cirka 1,5–2 kW i poolläge = cirka **9–10 kW**, allt hamnar i poolen. Gränserna är poolens värmeväxlare (hur mycket den släpper igenom vid 38 °C framledning, återstår att kontrollera) och husets huvudsäkring på 25 A, som energistyrningens säkringsvakt övervakar. Det poolen inte kan ta emot stannar i tanken, upp till 75 °C.

**Borrhål och utedel på sommaren.** Poolvärmen kommer från köldbäraren. Över en säsong tas några hundra kWh till några MWh extra värme ur berget, beroende på hur mycket poolens luftvärmepump täcker. Borrhålet har för lite effekt, inte för lite energi, och på sommaren återhämtar det sig, så:

- **Utedelen kommer först.** Under poolsäsongen är luften oftast varmare än köldbäraren, så förbikopplingsventilen öppnar batteriet (den befintliga regeln, luft ≥ köldbärare + 3 K). Batteriet måste sitta på det kalla köldbärarbenet, det som går från värmepumpen tillbaka till berget (håll det där när hydroniken ritas), så att köldbäraren värms av luften innan den når borrhålet. När köldbäraren lämnar batteriet varmare än berget (cirka 8 °C) **återför den faktiskt värme** till borrhålet. Så poolläge en varm dag tar ingen värme ur berget och kan till och med återladda det.
- **Gräns för kompressorn:** köldbäraren in i värmepumpen måste hålla sig inom kompressorns område för förångning. ESP32:an stänger batteriet när köldbärare in går över 18 °C. Kontrollera det mot APB42:s arbetsområde.
- **Inget poolläge från berget vid svalt väder.** När luften inte är varmare än köldbäraren (batteriet förbikopplat) går poolläget bara på ledig solel eller Home Assistants boost, aldrig på egen hand, och aldrig när köldbärare in är under +2 °C. **Undantag med frikyla:** medan kylan går får poolläget använda köldbäraren med batteriet förbikopplat om köldbärare in är minst +5 °C, eftersom värmen då kommer från huset (se [frikyla.md](frikyla.md)).

## Säkerhetskedja

Tre små 24 V DC-kretsar gör säkerhetsarbetet med vanliga brytare och reläer, så de fungerar även om ESP32:an hänger sig. Alla matas från 24 V DC-aggregatet i skåpets 24 V-halva genom en säkring på 1 A.

**Krets A, den hårda kedjan (håller K1 inne).** +24 V → nödstopp / servicebrytare → HP-pressostat (manuell återställning, öppnar vid cirka 27 bar(g)) → LP-pressostat (automatisk återställning, öppnar vid 1,5 bar(g), −19 °C) → hetgastermostat (öppnar vid 120 °C) → K1:s spole (24 V DC). Varje öppen kontakt fäller K1, vilket bryter omriktarens nätmatning.

**Krets B, startlovet (relä KR).** +24 V → ESP32:ans utgång "drift" → K1:s hjälpkontakt → KR:s spole. Det finns ingen rutinmässig vädring (läckagesensorn i lådan ersätter den), så inget luftflöde bevisas vid start och flödesvakten ingår inte längre i den här kretsen. ESP32:an ger "drift" bara medan läckagesensorn är frisk och har visat under 3 % LFL de senaste 60 s, det senaste veckovisa fläktprovet är godkänt (inom 8 dagar) och kontrollen av stilleståndstrycket är utan anmärkning. KR:s kontakt sluter omriktarens STO-ingång (plint 4→8, med 7→9 byglade); när KR faller tappar omriktaren momentet direkt. Omriktaren går i Modbus-läge (P1-11 = 0): där är STO den enda hårdkopplade frigivningen, och start, stopp och varvtal går via Modbus. DI1 är bara felåterställning i det läget (Coolvert-guiden V2.01, avsnitt 5.1.6), så den kopplas **inte** till KR (att sluta den vid varje start skulle återställa omriktarens fel av sig självt). **Ingen vevhusvärmare** (kontrollerat 26 dec 2026): Coolverts vevhusvärmning (P2-16) fungerar bara medan STO är sluten, och STO måste ligga kvar på KR, så P2-16 är avstängd. Ingen behövs: SCI:s datablad för APB42FAAMT kräver ingen vevhusvärmare; det tillåter upp till 4 × oljans massa i propan (0,9 L PZ46M, alltså cirka 3,6 kg; den här kretsen rymmer högst cirka 0,43 kg) och kompressorn klarade ett startprov med 1,1 kg flytande köldmedium utan vätskeavskiljare. Kompressorn står dessutom inomhus, varmare än förångaren som kyls av köldbäraren, så vid stillestånd vandrar propanen till förångaren, inte till oljan. **Mjuk start i stället:** efter ett stopp längre än 4 h, eller när givaren på hetgasledningen visar under 10 °C, kör ESP32:an kompressorn 2 min på lägsta varvtal medan expansionsventilen öppnar långsamt och sugöverhettningen är över 0 K, och ökar sedan som vanligt.

**Krets C, fläktspärren (kontaktor KF, felsäker).** +24 V → ESP32:ans utgång "fläkt av" → K1:s hjälpkontakt → KF:s spole. Fläkten är kopplad genom en *brytande* huvudpol i KF, så fläkten går så fort KF inte är spänningssatt. Det gör att fläkten startar på fullt varv när:

- ESP32:an släpper KF: vid varje läckagetecken, sensorlarm eller sensorfel, och för ett 1 minuts fläktprov en gång i veckan (i övrigt ingen rutinmässig vädring),
- ESP32:an startar upp, har kraschat eller saknar 24 V,
- någon brytare i krets A har öppnat (HP, LP, hetgas, nödstopp), eftersom K1:s hjälpkontakt då också öppnar.

Att LP-pressostaten löser ut är det hårdkopplade "läckagetecknet" från grundkraven: det fäller K1 och startar därmed fläkten. Läckagetecknen i programvaran (tryck som faller snabbare än 0,5 bar/s, stilleståndstryck under mättnadstrycket vid lådans temperatur, eller vid den kallaste köldbärartemperaturen minus 2 K medan köldbärarpumpen går och tills köldbärarrören har värmts upp igen, eftersom kall köldbärare drar ner stilleståndstrycket utan någon läcka) och ett larm eller fel från läckagesensorn i lådan hanteras av ESP32:an, som släpper KF och stoppar kompressorn.

**Fläkten är en ejektor, inte en ATEX-fläkt.** En vanlig 230 V-fläkt utomhus blåser ren uteluft genom ett munstycke in i ett blandningsrör; strålen drar med sig lådans luft, och blandningen går ut i det fria. Fläktmotorn ser bara ren luft, så den behöver ingen Ex-klassning och inget PTC-relä. Den kopplas av KF:s brytande pol som förut, och dess eget inbyggda termiska skydd skyddar den. Om fläkten stannar eller kanalerna blockeras ser flödesvakten inget flöde i det veckovisa fläktprovet eller vid ett larm: larm, och kompressorn är spärrad tills felet är åtgärdat. **Backspjäll i lådans suggren** (mellan lådan och ejektorn, öppnar bara mot ejektorn, lätt plast så att det öppnar vid några Pa): om utloppet är blockerat eller vinden blåser in i det skulle fläktens stråle annars kunna trycka luft bakåt in i lådan, ge övertryck i den och pressa ut eventuell läckt propan genom skarvarna till rummet. Dess tryckfall ingår i provet med tom låda. Om det veckovisa fläktprovet underkänns i luftflödeskontrollen spärrar ESP32:an kompressorn, larmar och stoppar sedan fläkten (spänningssätter KF), eftersom den inte gör någon nytta; vid läckagelarm eller sensorfel låter den fläkten gå ändå. Om en vanlig fläkt är stark nog är inte känt än: det måste först bevisas med den tomma lådan (se kontrollerna i slutet).

**Läckagesensorn sitter inne i lådan (Winsen ZRT510E-R290, beslutat 24 dec 2026).** Det är en infraröd (NDIR) propansensor gjord för att byggas in i värmepumpar med R290, certifierad enligt IEC 60335-2-40:2022, säkerhetsstandarden för värmepumpar som omfattar läckagesensorer inne i R290-aggregat. Den mäter 0–100 % av undre brännbarhetsgränsen (LFL), larmar vid 10 % LFL, svarar inom 15 s och är klassad för över 15 år utan kalibrering, med egen självtest och livslängdsräknare. I den här lådan (cirka 0,43 m³) är 10 % LFL under 2 g propan, jämnt blandat; vid golvet, där propan samlas, ser den en läcka ännu tidigare.

- **Varför den är godtagbar inne i lådan:** den går på 5 V och drar cirka 0,3 W (1,5 W som mest medan värmaren mot kondens går), den har inget relä, inga brytande kontakter och ingen het yta, och den är byggd för just den här platsen. Den har ingen Ex-märkning, så håll allt runt den på låg energi och bryt aldrig dess krets spänningssatt inne i lådan.
- **Matning:** ett eget 5 V DIN-aggregat i skåpets 24 V-halva (t.ex. Mean Well HDR-15-5, trimmat till 5,05 V vid sensorn; modulen vill ha 5,0 ± 0,1 V), genom en säkring på 0,5 A, så att en kortslutning i lådan bara kan dra en liten, begränsad ström. Inte från ESP32:ans 5 V eller tryckgivarnas matning.
- **Kabel och genomföring:** en obruten skärmad kabel med 2 par (W23, 2×2×0.5: ett par 5 V/0 V, ett par RS485 A/B) från skåpet till sensorn, genom en gastät kabelförskruvning (M16 med tätningsinsats) i lådans vägg. Ingen plint, kontakt eller relä inne i lådan; den enda skarven är modulens egen 5-poliga kontakt (typ XH) på själva sensorn, som bara sätts i eller dras ur med 5 V-säkringen urtagen.
- **Var i lådan:** lägsta punkten, 2–5 cm ovanför lådans golv, under kompressorns och plattvärmeväxlarnas lödfogar, utanför friskluftsintagets direkta stråle (den får inte sitta i kraftigt drag) och där inget kondensvatten droppar på den. Öppningen riktad åt sidan eller nedåt.
- **Egen RS485-ledning, inte på Modbus-kedjan:** den talar Modbus RTU med fast 2400 baud, 8 databitar, ingen paritet, 2 stoppbitar, adress 1, medan omriktaren, SEC611 och mätaren delar en snabbare inställning. Den får därför en andra RS485-port. Ingen NORVI-modell har två RS485-portar, och ESP32:an har inga lediga stift kvar (kontrollerat 26 dec 2026), så porten hänger på den I2C-buss som relämodulen och DS2482-800 redan använder: en I2C dubbel-UART (WK2132, t.ex. DFRobot DFR0627, ESPHome `wk2132_i2c`, brytare på 0x70 så att den använder 0x70–0x73) och en 3,3 V RS485-transceivermodul med automatisk riktning (A7), utan avslutningsmotstånd vid 2400 baud över 5 m (portens bias-motstånd håller ledningen i vila). ESP32:an läser den varje sekund: register 0x0110 (1 = mäter), 0x0111 (läckageflagga), 0x0112 (felbitar), 0x0113 (koncentration, % LFL × 10).
- **Vad ESP32:an gör med det** (allt räknas som larm, inte som "ingen gas"):
 - Läckageflagga, eller 10 % LFL eller mer: stoppa kompressorn, kör fläkten på fullt flöde, meddela Home Assistant och förbli spärrad tills du återställer den.
 - 3–10 % LFL: kör fläkten och ge servicelarm (kompressorn får fortsätta gå medan värdet sjunker).
 - **Inget giltigt svar på 5 s**, mäter inte 60 s efter start, eller felbitarna 0, 1, 3, 4 eller 5 satta (internt fel, utanför området, självtest underkänt, sensorfel, livslängden nådd): behandla exakt som en läcka (kompressorn stoppar, fläkten går, larm). Bit 6 (närmar sig livslängdens slut) är bara en påminnelse om att beställa en ny sensor.
 - Om själva ESP32:an stannar faller KF och fläkten går (krets C), och startlovet faller (krets B), som förut.
- **Den är inte hårdkopplad.** Modulen har bara sin RS485-utgång, ingen larmkontakt, så kompressorstoppet går via ESP32:an. Därför räknas tappad kommunikation och varje felbit som larm. Om en hårdkopplad kontakt önskas senare är närmaste alternativet Danfoss DST G290 (073G2062: 24 V, Modbus plus ett relä som öppnar vid larm, med ATEX-försäkran för reläet), vars kontakt kan sitta i krets A, men Danfoss säljer den till branschen i flerpack.
- **Ingen rutinmässig vädring.** Sensorn bevakar lådan hela tiden, så spolningen varje timme och spolningen före varje start är borttagna. Fläkten går bara vid larm, sensorfel eller annat läckagetecken, och för ett 1 minuts fläktprov en gång i veckan (bevisar fläkten, kanalerna och flödesvakten). Kontrollerat mot hur snabbt lådan kan bli brännbar (låda cirka 0,43 m³, LFL cirka 16 g blandat, larm vid 10 % = cirka 1,6 g):
 - En långsam läcka löser ut larmet vid ungefär en tiondel av den brännbara mängden, och fläkten går några sekunder senare.
 - Fläkten byter vid 316 m³/h lådans luft ungefär var 5:e sekund och håller en läcka på upp till cirka 3 g/s under LFL (cirka 1 g/s ger 30 % LFL). Att gå från 10 % till 100 % LFL inom sensorns svarstid på 15 s kräver en läcka på cirka 1 g/s eller mer, alltså ett brustet rör, inte ett nålhål; spolningen före start täckte aldrig det fallet heller.
 - Vad spolningen före start däremot täckte: en sensor som slutar fungera utan att det märks (visar 0 utan felbit) under ett långt stillestånd med en läcka. Det kräver två fel samtidigt. Sensorns egen självtest, felbitarna, tändarprovet var 6:e månad och dess livslängdsräknare täcker det, och det finns ingen öppen kontakt eller het yta vid starten (täta brytare, hermetisk kompressor, stängd kopplingslåda). IEC 60335-2-40 godtar en läckagesensor som startar ventilationen, utan rutinmässig spolning.
 - Sensorfel, inget svar eller passerad livslängd: fläkten går och kompressorn står still tills felet är åtgärdat.
- **Ingen rumsdetektor behövs.** Allt köldmedium finns inne i lådan, och köldbärar- och värmekretsens avtappnings- och avluftningspunkter är dragna ut i det fria eller in i lådan (se README), så Shelly Gas är struken. Den kan fortfarande läggas till senare som ett billigt extra larm i rummet.
- **Så provas den:** vid driftsättning och var 6:e månad, håll en puff från en otänd tändare (propan/butan) vid sensorns öppning genom en servicepanel, med kompressorn av, och kontrollera att värdet stiger, att fläkten startar och att Home Assistant larmar. Butan läses med en annan känslighet, så detta kontrollerar att den reagerar, inte dess noggrannhet. Skriv upp installationsdatum; modulen räknar själv sina dagar i drift (register 0x014E).

- **Flödesvakt över en strypfläns, inte över fläkten.** En vakt över fläkten läser *mer* tryck när intaget är blockerat, så den kan säga "OK" utan att någon luft rör sig. Sätt i stället en plåt med ett skarpkantat hål på 125 mm i lådans eget Ø160 friskluftsintag, och låt differenstryckvakten (t.ex. Huba Control 630 eller Siemens QBM81, område 20–300 Pa) mäta över den plåten. Då ger ett blockerat intag, ett blockerat utlopp eller en svag ejektor alla för lite flöde, och vakten öppnar. Eftersom plåten sitter i luften *in i lådan* bevisar den sug från själva lådan, inte bara att fläkten går. Dess kontakt går bara till ESP32:an (DI1): den bevisar luftflödet i det veckovisa fläktprovet och vid varje larm; inget luftflöde då = larm och kompressorn spärras.
 - **Börvärde från fyllningen på märkskylten.** Luftflödet som ska bevisas är 30 × fyllning ÷ propanens undre brännbarhetsgräns (0,038 kg/m³). Konstruktionen begränsar fyllningen till 400 g, vilket ger **316 m³/h, cirka 53 Pa** över plåten (handberäkning, flödeskoefficient cirka 0,61; 400 m³/h vore cirka 85 Pa). Om den slutliga fyllningen på märkskylten är lägre kan börvärdet vara lägre (350 g: 276 m³/h, cirka 41 Pa). Vinterluft visar cirka 12 % för högt vid samma flöde, så ställ vakten vid milt väder med en luftflödesmätare, på värdet för det flöde som krävs plus 5 %.
 - **Ejektorn måste ge gott och väl mer än börvärdet** genom de verkliga kanalerna, annars fladdrar vakten vid gränsen: sikta på cirka 365 m³/h uppmätt för 400 g fyllning. Själva plåten kostar cirka 20 Pa vid det flödet.
 - **Tryckuttag:** ett 1 kanaldiameter (160 mm) före plåten och ett en halv diameter (80 mm) efter, med minst 5 diametrar (0,8 m) rak kanal före plåten och 3 (0,5 m) efter. Montera vakten inomhus, högre än uttagen, med slangarna lutande ner mot kanalen så att kondens rinner tillbaka.
 - **Kontroll av vakt som fastnat:** före varje fläktprov, med fläkten fortfarande av, kontrollerar ESP32:an att vakten visar "ingen luft". Om den visar "luft" med fläkten av är vakten eller dess slangar trasiga: provet underkänns, ingen kompressorstart, larm.
- **Täta kontakter inne i lådan.** HP- och LP-pressostaten och hetgastermostaten är de enda brytande kontakterna inuti. Köp typer med hermetiskt slutna kontakter som tillverkaren anger för A3 / R290 (till exempel Danfoss ACB-pressostater; kontrollera R290-godkännandet för exakt kod). En vanlig öppen KP-pressostat är inte godtagbar inuti.
- **HP-pressostaten måste ha manuell återställning** (EN 378). Efter en utlösning trycker du på dess återställningsknapp, vilket betyder att lådan öppnas: kontrollera först att läckagesensorn visar 0 % LFL, och kör fläkten för hand en minut om den inte gör det.
- **Elpatronens överhettningsskydd** (manuell återställning, cirka 90 °C) sitter i den gemensamma spolmatningen till K2a–K2c, på samma sätt.
- **Om frysrisk:** när ett fel håller fläkten igång i timmar dras kall uteluft genom lådan. ESP32:an ska larma, och vattenrören inuti får inte frysa; isolera dem.

Ritningen nedan visar de tre kretsarna.

Ritat på [blad 2 · Säkerhetskedja](wiring/sheet-2-safety-chain.svg). Flödesvakten går bara till DI1. KR:s kontakter: STO, SEC611:s RUN-ingång (potentialfri kontakt, register 40077 = 1), två lediga (Finder 55.34, 4 växlande). Omriktarens DI1 är inte kopplad (felåterställning i Modbus-läge). K1 behöver tre slutande hjälpkontakter (krets B, krets C, DI2). Varje DC-spole som kopplas av ett relä får ett transientskydd (diod- eller varistormodul).

## Styr- och signalkablage

ESP32:an talar med omriktaren, EEV-regulatorn och energimätaren över en Modbus-kabel, och sköter pumpar, ventiler, fläkt och elpatron med egna utgångar. EEV-regulatorn läser själv sugtryck och sugtemperatur och håller överhettningen på egen hand; ESP32:an läser bara dess värden. ESP32:an läser själv hetgastryck och hetgastemperatur, eftersom Sanhua-regulatorn bara har en tryckingång.

**EEV: Sanhuas ventil och regulator (ändrat 2026-12-18).** Ventilen är en Sanhua DPF 2.0C (säte 2,0 mm, Kv 0,16, 1/4" lödning) med en 12 V *unipolär* spole, PQ-M10012-004002. Regulatorn är Sanhua **SEC611-R6**: den driver Sanhuas DPF-/LPF-ventiler direkt, så ingen egen ventilinställning behövs, och "-R6" betyder att den har Modbus RS485. Den går på 24 V AC eller DC och vill ha minst 15 VA. Den ersätter Carel EVD Evolution och Danfoss ETS 6.

**Lägg till Sanhuas superkondensatormodul SP02 (10680004702).** Det finns ingen magnetventil i vätskeledningen, så vid ett strömavbrott skulle EEV stå kvar öppen och låta vätska rinna in i kompressorn. SP02 håller regulatorn vid liv i minst 25 s så att den hinner stänga ventilen. Den gör samma jobb som Carel Ultracap.

### Modbus RS485-buss

Ett tvinnat, skärmat par går ESP32 → Coolvert (plint 2 = A+, 3 = B−, 1 = 0 V) → SEC611 → energimätare, som en kedja, inte en stjärna. Sätt ett motstånd på 120 Ω över A/B vid första och sista enheten, anslut skärmen till jord bara i ESP32-änden, och ta med 0 V-ledaren hela vägen. Adresser: 1 omriktare, 2 SEC611, 3 mätare, alla med samma hastighet och format. Använd **9600 8N1**, SEC611:s grundinställning (enligt dess manual); Coolvert har 115,2 kbps från fabrik, så sätt P6-02 = 0 och P6-03 = 0, och ställ mätaren likadant. Ställ omriktarens skydd för tappad kommunikation så att den stannar om Modbus tystnar.

### ESP32:ans in- och utgångar

| Signal | ESP32-sidan | Går till | Anmärkning |
| --- | --- | --- | --- |
| Elpatronens element 1 | NORVI-relä R0 (GPIO14) | K2a:s spole, via överhettningsskyddet | Bara när kompressorn är av eller < 60 rps |
| Elpatronens element 2 | NORVI-relä R1 (GPIO12) | K2b:s spole, via överhettningsskyddet | |
| Startlov | NORVI-relä R2 (GPIO13) | KR:s spole (krets B) | KR sluter omriktarens STO; start och varvtal via Modbus |
| Elpatronens element 3 | NORVI-relä R3 (GPIO15) | K2c:s spole, via överhettningsskyddet | |
| Ledig | NORVI-relä R4 (GPIO2) | | |
| Fläktspärr | NORVI-relä R5 (GPIO33) | KF:s spole (krets C) | Spänningssatt = fläkt av |
| Varmvattenventil | Relämodulens kanal 1 (växlande) | Tonhe 24 V DC motorkulventil, 3-tråds (W17) | Relä på = A, tankens topp (varmvatten); av = B, tankens mitt (värme och pool), viloläget |
| Poolventil | Relämodulens kanal 2 (växlande) | Tonhe 24 V DC motorkulventil, 3-tråds, efter radiatorshunten (W24) | Relä på = pool; av = radiatorer, viloläget |
| Radiatorshunt | Relämodulens kanal 3 och 4 (öppna / stäng) | 3-punktsställdon, 24 V AC, på radiatorshunten vid tanken (W27) | ESP32:an stegar den till börvärdet för shuntens framledning; båda av = står kvar. Kanal 3 matas genom kanal 4:s brytande kontakt |
| Radiatorpump | Relämodulens kanal 5 | Gränssnittsrelä K3 i 400 V-halvan, som kopplar pumpens 230 V (W26), via gränstermostat B7 | På när radiatorer eller pool tar värme |
| Kylpump (tillval, frikyla) | Relämodulens kanal 6 | Gränssnittsrelä K4 i 400 V-halvan, som kopplar pumpens 230 V (W28) | Bara när frikyla är installerad, se [frikyla.md](frikyla.md) |
| Kylflänsfläkt | Relämodulens kanal 7 | 24 V DC-fläkt på omriktarens flänsar (från säkring F15) | På över 55 °C på kylflänsen, av under 45 °C |
| Utedelens fläkt | Relämodulens kanal 8 | Gränssnittsrelä K5 i 400 V-halvan, som kopplar fläktens 230 V (W29) | På medan utebatteriet är inkopplat i köldbäraren (förbigångsventilen öppen) och köldbärarpumpen går |
| Förbikopplingsventil för utedelen | Relämodulens kanal 11 (växlande) | 24 V AC-ställdon | Öppnar batteriet när luft > köldbärare + 3 K; stänger över 18 °C köldbärare in. Med frikyla: stängd under kylning, och juni–augusti när köldbärare in är över 8 °C |
| Köldbärarpumpens varvtal | Transistorutgång T0.0 (GPIO26, PWM) | PWM-ingång på Grundfos UPM GEO | Via pumpens egen signalkabel |
| Värmebärarpumpens varvtal | Transistorutgång T0.1 (GPIO27, PWM) | ALPHA2 GO via kabel 99165309 | Slå på PWM-läget en gång i appen Grundfos GO |
| Luftflöde bevisat | DI0 (GPIO18) | Flödesvaktens utgång | Kontrolleras i det veckovisa fläktprovet och vid varje larm |
| Säkerhetskedja OK | DI1 (GPIO39) | K1:s hjälpkontakt | Öppen = HP, LP, hetgas eller nödstopp har löst ut |
| Fel på omriktaren | DI2 (GPIO34) | Coolverts relä 10/11 | Går också att läsa via Modbus |
| Larm från EEV-regulatorn | DI3 (GPIO35) | SEC611:s reläutgång (30 V DC / 3 A) | Går också att läsa via Modbus |
| Överhettad elpatron | DI4 (GPIO19) | Skyddets lediga kontakt | Om skyddet har en |
| Ventilernas ändlägen (om ventilerna köps med ändlägesbrytare) | DI5 (GPIO21), DI6 (GPIO22) | Varmvattenventilen "i A", poolventilen "på pool" | Annars kontrollerar ESP32:an ventilerna via temperaturen (se "Motorkulventiler") |
| Poolflöde bevisat | DI7 (GPIO23) | Flödesvakt på växlarens poolsida (W25) | Poolläge bara med flöde |
| Begäran om solöverskott | Över nätverket från NORVI-energistyrningen (Shelly-stil `/rpc/Switch.Set`, id 0–2) | Ett på/av per elpatronsteg, skickas om var 30 s | Ignoreras om äldre än 2 minuter |
| Begäran om poolvärme | Över nätverket från energistyrningen (brytar-id 3) och Home Assistant (boost, börvärde) | Flexibel sollast, skickas om var 30 s | Ignoreras om äldre än 2 minuter |
| Vattentemperaturer | I2C → DS2482-800 1-wire-master, fyra separata slingor (W20a värmepump, W20b tankrum, W20c poolväxlare, W20d uteluft) | DS18B20-givare i dykfickor | Köldbärare in/ut, värme fram/retur (vid värmepumpen), tank topp/mitt/botten (styr laddningen; botten över 45 °C spärrar laddning), radiatorshuntens framledning (gräns 55 °C), poolvatten in i växlaren, poolväxlarens primärretur, uteluft |
| Hetgastryck | ADS1115 (A8) ingång A0, via en spänningsdelare 10 kΩ / 22 kΩ (4,5 V → 3,09 V) | Tryckgivare Sanhua YCQB04H50, 0–34,5 bar, 0,5–4,5 V, 5 V matning från G4 | Används för HP-nedrampning vid 25 bar(g) och läckagedetektering. Utanför 0,3–4,7 V (före spänningsdelaren) = trasig givare eller kabel |
| Kontroll av givarmatningen | ADS1115 ingång A2, samma spänningsdelare 10 kΩ / 22 kΩ på G4:s 5 V | — | Givaren är ratiometrisk: trycket räknas om efter den uppmätta matningen |
| Hetgastemperatur | ADS1115 ingång A1, NTC till 0 V med 10 kΩ från 3,3 V | Högtemperatur-NTC, 50 kΩ vid 25 °C (B 3950), fastklämd inom 150 mm från kompressorns utlopp | Sänk varvtalet vid 110 °C; stoppet vid 120 °C ligger kvar på den hårdkopplade termostaten |
| Modbus | RS485-port | Omriktare, SEC611, mätare | Se ovan |
| Läckagesensor | Andra RS485-porten (2400 8N2) | Winsen ZRT510E-R290 i lådan (W23) | Uteblivet svar eller fel = larm |

**Kortet: NORVI IIOT AE01-R** (8 digitala ingångar, 6 reläer, 2 transistorutgångar, en RS485-port, I2C på expansionsporten; Wi-Fi, vilket räcker eftersom styrningen går utan nätverket). Stiftnumren ovan följer styrprogrammet (firmware/heatpump.yaml); bara GPIO14 är bekräftat i NORVI:s dokument, så kontrollera varje relä och ingång på bänken före inkopplingen. Allt annat hänger på I2C-bussen (GPIO16/17): 16-kanals 24 V-relämodulen (typ XL9535, adress 0x20), 1-wire-mastern DS2482-800 (0x18), läckagesensorns RS485-port WK2132 (0x70–0x73) och ADS1115 (A8, 0x48), bredvid NORVI:s egen OLED (0x3C).

- **Varför KR, KF och K2a–K2c sitter på NORVI:s egna reläer:** ett relä på ett I2C-kort behåller sitt senaste läge om ESP32:an hänger sig eller dör. De säkra lägena (kompressorn stannar, fläkten går, elpatronen av) får inte bero på det, så de fem sitter på reläer som styrs direkt från ESP32:ans stift och faller vid omstart, krasch eller förlorad 24 V. ESPHomes watchdog startar om en ESP32 som har hängt sig, och det återställer också relämodulen till allt av.
- **Vad relämodulen kan lämna på om ESP32:an dör för gott:** ventiler och shunt står kvar där de är, pumparna och fläktarna behåller sitt läge. Inget av det är en säkerhetsfunktion, utom en radiatorshunt som står öppen med het tank. Därför går spolen till radiatorpumpens K3 genom **B7, en anliggande gränstermostat på 60 °C** på radiatorernas framledningsrör (automatisk återställning): över 60 °C stoppas pumpen via ledningen, vad ESP32:an än gör. Både radiatorerna och poolväxlaren får sitt flöde från den pumpen.
- **ADS1115 på 3,3 V,** ingen nivåomvandlare: I2C-ledningarna stannar på 3,3 V. Givarens 0,5–4,5 V går in via en spänningsdelare 10 kΩ / 22 kΩ (faktor 0,6875, så 4,7 V → 3,23 V, inom ingångens område), förstärkning ±4,096 V. Givarens 5 V kommer från omvandlaren 24 → 5 V, G4. De digitala ingångarna är 24 V-typer, kopplade med +24 V från F13 genom fältkontakterna.

### Inkoppling av EEV-regulatorn (Sanhua SEC611-R6)

| Anslutning på SEC611 | Kopplas till | Kabel |
| --- | --- | --- |
| Matning 24 V | 24 V DC-aggregatet genom en egen säkring på 1 A (eller en egen 24 V AC-transformator, ≥ 15 VA), med superkondensatormodulen SP02 inkopplad som dess manual visar | 2 × 1.0 mm² |
| Ventilutgång (12 V DC, unipolär) | DPF-spolen PQ-M10012-004002 (5–6 trådar, gemensam + 4 faser); följ färgordningen i SEC611-manualen | Spolens egen kabel; förläng i 24 V-halvan med LiYCY om den är för kort |
| Tryckingång | Sugtryckgivare Sanhua YCQB02H01 (HC), 0–20 bar, 0,5–3,5 V, 5 V från SEC611 | Givarens egen 2 m-kabel (YCQB02H18 har 4,9 m) |
| Temperaturingång | NTC för suggas (Sanhua NTC2A1 eller den typ manualen anger), fastklämd på sugröret efter förångaren | 2-ledare |
| Reläutgång | NORVI DI3 (larm) | 2 × 0.5 mm² |
| RS485 | Modbus-kedjan | som ovan |

Följ plintmärkningen på enheten; katalogen anger inga plintnummer. Om SEC611 har en ingång för drift/stopp, mata den från en ledig KR-kontakt så att ventilen stänger varje gång kompressorn stannar; om inte skickar ESP32:an start/stopp över Modbus.

### Pumpar och ventil

- **Grundfos PWM-ingångar** vill ha en fyrkantvåg på 4–24 V vid 100–4000 Hz, från en utgång med öppen kollektor. En transistorutgång på NORVI gör det direkt; ett rent ESP32-stift behöver en liten transistor eller optokopplare. Ställ båda pumparna på värmeprofilen, där en bruten signalledare gör att pumpen går på fullt varv (ofarligt i båda kretsarna).
- **ALPHA2 GO** måste ställas i externt PWM-läge en gång med appen Grundfos GO, sedan ansluts signalkabeln 99165309.
- **Radiatorshuntens ställdon:** 24 V AC, 3-punkts (ESBE ARA643, eller den gamla shuntens egen motor om den är 24 V). Om den gamla motorn är 230 V, byt den mot en på 24 V i stället för att dra in 230 V i 24 V-halvan.
- **Utedelens förbikopplingsventil:** förblir en ESBE VRG131 med 24 V AC-ställdonet ARA643 (3-punkts, 30 s), på 24 V AC-transformatorn. De billiga kulventilerna är klassade från 0 °C, och köldbäraren når −8 °C.

### Motorkulventiler (varmvattenventil och poolventil, ändrat 26 dec 2026)

Båda växelventilerna är **3-vägs motorkulventiler i Tonhe T25-B3-serien** (t.ex. A150-T25-S3-B): DN25, L-borrade, 24 V DC, högst 500 mA, cirka 5 s från ände till ände, 0–95 °C, PN10, IP67, med handmanövrering. De ersätter ESBE-ventilerna med ARA643-motorer.

- **Inkoppling, 3-trådstyp med "två styrledare" (CR02-stil):** en gemensam ledare (0 V) och en ledare för varje ändläge. Motorn går till det ändläge vars ledare har +24 V och stannar där på sin egen gränsbrytare. Koppla den till **ett växlande relä**: reläets gemensamma till +24 V DC genom en säkring på 1 A, den brytande kontakten till ledaren för viloläget, den slutande kontakten till den andra ledaren. Så får ventilen alltid besked om var den ska stå, och ett relä som faller (ESP32 stoppad eller startar om, relämodulen strömlös) skickar den till viloläget: varmvattenventilen till tankens mitt, poolventilen till radiatorerna.
- **Vid strömavbrott** står ventilen kvar där den var, eftersom den här typen saknar fjäder och kondensator. Inget går ändå under ett avbrott, och när strömmen kommer tillbaka är reläet av, så ventilen går till viloläget inom cirka 5 s. Om en version med "power-off return" erbjuds för samma pris, ta den, men inkopplingen ovan behöver den inte.
- **Gångtid i styrsekvensen:** innan varmvattenventilen växlar rampar kompressorn ner till sitt lägsta varvtal, som förut. Sedan växlar reläet, ESP32:an väntar **15 s** (3 × gångtiden på 5 s), och först då rampar kompressorn upp igen. En L-borrad kulventil är kort stängd mot båda utloppen halvvägs genom vridningen. Vid lägsta varvtal i de sekunderna är det ofarligt, och värmepumpens pump arbetar bara mot den ett ögonblick. För poolventilen: flöde bevisat i 30 s först (som förut), växla sedan, vänta därefter 15 s innan poolläget värmer.
- **Kontroll att en ventil verkligen rörde sig:**
 - Om ventilerna köps med ändlägesbrytare (en version "with feedback" med 5–7 trådar), koppla varmvattenventilens kontakt "i A" och poolventilens "på pool" till digital ingång 6 och 7. Ingen bekräftelse inom 20 s = larm.
 - Utan brytare kontrollerar ESP32:an via temperaturen. Under en varmvattenladdning måste tankens toppgivare börja stiga inom 10 minuter. I poolläge måste poolväxlarens primärretur stiga över poolens temperatur inom 5 minuter.
 - **En varmvattenventil som fastnat** betyder att kompressorn stoppar och Home Assistant får ett larm. Det är inte farligt, eftersom högtrycksgränsen och stoppet vid 57 °C fortfarande gäller.
 - **En poolventil som fastnat på pool under eldningssäsongen** betyder att radiatorerna tappar värme. Det ger larm, och ventilen kan vridas tillbaka för hand.
- **Strömförbrukning:** de två ventilerna drar upp till 0,5 A var, men bara de 5 s de går. Tillsammans med ESP32, SEC611, kontaktorspolarna och kylflänsfläkten hamnar 24 V DC-aggregatet på 60 W nära sin gräns. **Använd ett aggregat på 100 W** (Mean Well HDR-100-24) i stället.

## Kabellista

Cirka 25 kablar totalt. **Använd längderna i [wiring/README.md](wiring/README.md#kontroll-av-spänningsfall-och-signaler-26-dec-2026)** (kontrollerade 26 dec 2026 för skåpet på vänster vägg, tanken i rummet intill, utedelen 4 m bort): cirka 3,5–4 m till värmepumpen, 4,3 m till tankrummet, 8–10 m utomhus, 15 m till poolväxlaren. Siffrorna 1,5 och 2 m nedan kommer från skåpets gamla plats; givarkablar på 2 m från fabrik är för korta. Mät på plats före köp och lägg till 0,3 m på var och en. Varje kabel får en tryckt märkning i båda ändar med sitt nummer (W01, W02 …).

| Nr | Från → till | Kabeltyp | Area | Längd (m) |
| --- | --- | --- | --- | --- |
| W01 | Husets elcentral → huvudbrytare Q0 (400 V-halvan) | EKK Light / FQ, fast installation | 5G2.5 + extra PE 2.5 | på plats |
| W02 | Coolvert U/V/W/PE → kompressorns kopplingslåda | Skärmad motorkabel (t.ex. Lapp ÖLFLEX CLASSIC 110 CY) | 4G1.5 | 1,5 |
| W03 | K2a–K2c → elpatron (ett ledarpar per element) | Värmetålig flexibel (t.ex. ÖLFLEX HEAT 180 SiF) | 5G1.5 (element för 230 V, med N) eller 4G1.5 (element för 400 V) | 1,5 |
| W04 | 400 V-halvan → köldbärarpump | Flexibel PVC/gummi (H05VV-F) | 3G1.0 | 1,5 |
| W05 | 400 V-halvan → värmebärarpump | H05VV-F | 3G1.0 | 1,5 |
| W06 | 400 V-halvan (KF) → ejektorfläkt utomhus | H07RN-F (gummi, köldtålig) | 3G1.5 | på plats |
| W24 | 24 V-halvan → poolventil (Tonhe 24 V DC, 3-tråds), på radiatorernas framledning efter shunten, vid tanken där poolrören grenar av | LiYY | 4×0.75 (3 används; 7×0.75 med ändlägesbrytare) | 2–4 |
| W26 | 400 V-halvan (K3) → radiatorpump vid tanken | H05VV-F | 3G1.0 | 2–4 |
| W28 | 400 V-halvan (K4) → kylpump (tillval, frikyla) | H05VV-F | 3G1.0 | 1,5–3 |
| W29 | 400 V-halvan (K5) → utedelens fläkt, via en låsbar servicebrytare vid utedelen | H07RN-F (gummi, tål UV och kyla) | 3G1.5 | 10 |
| W27 | 24 V-halvan → radiatorshuntens ställdon vid tanken (24 V AC, 3-punkts) | LiYY 4×0.75 | 4×0.75 | 2–4 |
| W31 | 24 V-halvan → gränstermostat B7 på radiatorernas framledningsrör (i matningen till K3:s spole) | LiYY 2×0.75 | 2×0.75 | 2–4 |
| W25 | 24 V-halvan → poolens flödesvakt vid poolväxlaren (på väggen ovanför poolpumpen) | Skärmad styrkabel | 2×0.75 (3G0.75 om den behöver matning) | 10 (antaget, avståndet inte uppmätt än) |
| W23 | 24 V-halvan (5 V-aggregat + andra RS485-porten) → läckagesensorn i lådan, genom en gastät förskruvning | Tvinnade par, skärmad (t.ex. UNITRONIC Li2YCY (TP) 3×2×0.5): två par +5 V/0 V parallellt (håller spänningsfallet vid 0,3 A till 0,05 V), ett par RS485 | 3×2×0.5 | 5 |
| W09 | Modbus-kedja: ESP32 → omriktare → SEC611 → mätare | Tvinnade par, skärmad, 120 Ω (t.ex. UNITRONIC Li2YCY (TP) 2×2×0.22) | 2×2×0.22 | 1,5 (mest inne i skåpet) |
| W10 | 24 V-halvan → lådan: säkerhetskedja (HP, LP, hetgastermostat) | Skärmad styrkabel | 7G0.75 | 1,5 |
| W11 | SEC611 → DPF-spole | Spolens egen kabel, obruten in i lådan; förläng i 24 V-halvan om den är kort | som levererad | 3 |
| W12 | SEC611 → sugtryckgivare | Givarens egen kabel; ta YCQB02H18 (4,9 m), eftersom den på 2 m (YCQB02H01) är för kort från vänster vägg | 3-ledare | 3 |
| W13 | ADS1115 A0 (via spänningsdelare) och G4 5 V → hetgastryckgivare | Givarens egen kabel | 3-ledare | 2 |
| W14 | SEC611 → NTC för suggas; ADS1115 A1 → hetgas-NTC | Givarkabel som levererad, förläng med LiYCY 2×0.5 | 2×0.5 | 2 |
| W15 | 24 V-halvan → köldbärarpumpens PWM | Pumpens signalkabel, förläng med LiYCY 3×0.5 | 3×0.5 | 1,5 |
| W16 | 24 V-halvan → värmebärarpumpens PWM | Grundfos 99165309 + LiYCY 3×0.5 | 3×0.5 | 1,5 |
| W17 | 24 V-halvan → varmvattenventil (Tonhe 24 V DC, 3-tråds) | Ventilens kabel + LiYY | 4×0.75 (3 används; 7×0.75 med ändlägesbrytare) | 1,5 |
| W18 | 24 V-halvan → förbikopplingsventil utomhus | Klassad för utomhusbruk, UV-tålig (H07RN-F eller PUR) | 4×0.75 | på plats |
| W19 | 24 V-halvan → flödesvakt för luft (DI1) | Skärmad styrkabel | 4G0.75 | på plats |
| W20a–d | 1-wire-slingor från DS2482-800, en per område, givarna på rad (inga långa grenar): a värmepump, b tankrum, c poolväxlare, d uteluft | Skärmad CAT6 F/UTP (DQ+GND ett par, VDD+GND ett annat, skärmen jordad vid skåpet) | 4×2×0.5 | a 4, b 5, c 15 (antaget), d 10 |
| W21 | Tankens överhettningsskydd → gemensam spolmatning till K2a–K2c | Värmetålig styrkabel | 3G0.75 | 1,5 |

- W07 och W08 är borta: 230 V-matningen till 24 V-aggregaten och 24 V-ledarna till K1, K2a–K2c, KF, STO, DI1 och omriktarens relä är nu korta ledare inne i skåpet, genom mellanväggen (se "Ett elskåp").
- Håll 400 V-, 230 V- och motorkablar (W01–W06, W26, W28, W29) åtskilda från alla signalkablar (W09–W21, W23–W25, W27, W31): minst 100 mm i det korta utrymmet bredvid lådan, 200 mm på längre parallella sträckor.
- Bara skärmade, runda kablar med fyllda kärnor går in i propanlådan (W02, W10–W14). Fyllningen hindrar gas från att vandra inne i kabelmanteln.
- Använd ändhylsor på varje mångtrådig ledarände, och lämna en slinga på 100 mm extra kabel i varje ände för service.

## Jordning och potentialutjämning

Varje metalldel är ansluten till en jordskena i skåpets 400 V-halva, i stjärnform, så att ett fel löser ut dvärgbrytaren eller jordfelsbrytaren och ingen del kan hålla en statisk laddning nära R290.

| Del | Ledare till jordskenan | Hur |
| --- | --- | --- |
| Inkommande matning | PE i W01 + extra 2,5 mm² PE (omriktarens läckström > 3,5 mA) | Båda på jordskenan |
| Omriktaren Coolvert | Dess PE-plint, plus motorkabelns skärm klämd mot skåpets montageplåt | EMC-klämma |
| Kompressor | PE-ledaren i W02 till dess jordbult; skärmen 360° i EMC-förskruvningen | Jordbult i kopplingslådan |
| Lådans kantram | 6 mm² gröngul till jordskenan | Ringkabelsko, tandad bricka, på ren metall |
| Varje avtagbar panel på lådan | 4 mm² flexibel fläta eller gröngul ledare till ramen | Så att den är jordad även öppen och inte glöms vid återmontering |
| Skenramar inuti (kompressorbas, hyllor för plattvärmeväxlarna) | 4 mm² till kantramen, eller en tandad bricka i ett skruvförband | Kontrollera < 1 Ω med multimeter |
| Köldmediekretsens koppar | Ansluten via kompressorskalet; lägg till en 4 mm² klämma på sugröret | Jordklämma för rör |
| Hydronikens ram och rör | 6 mm² till jordskenan; överbrygga plaströrsdelar och pumpkopplingar med en klämma på varje sida | Jordklämmor för rör |
| Tank och elpatron | Elpatronens PE i W03; 6 mm² från tankens mantel till jordskenan | |
| Frånluftskanal och ejektor (metall) och fläkt | Fläktens PE i W06; 4 mm² förbindning över varje kanalskarv och flexibel del | Statisk elektricitet får inte byggas upp i frånluftsvägen |
| Skåpets stomme, dörr, mellanvägg, montageplåt och DIN-skenor | Dörr: 4 mm² fläta till stommen; mellanvägg och plåt: skruvade med tandade brickor, plus 4 mm² till jordskenan | Jorda 24 V-aggregatets 0 V till jordskenan i en enda punkt |

- Färg och pulverlack isolerar: skrapa till ren metall under varje kabelsko för jord, eller använd tandade brickor.
- Husets huvudjordning (PE i matningen) är referensen. Sätt inte ner ett separat jordspett.
- Mät efter bygget genomgång från varje del till jordskenan och isolationsresistansen i varje krets, och spara värdena i din tekniska dokumentation.

### Extra isolering, utöver jorden

Dubbel isolering används överallt där det är praktiskt, men den kan inte ersätta jorden här. Kompressorn, omriktaren, pumparna och fläkten är utrustning av klass I, byggd för att jordas. Omriktaren läcker över 3,5 mA till jord i normal drift. Propanlådan av metall måste jordas mot statisk elektricitet. Så varje jordförbindning i tabellen ovan står kvar, och de här åtgärderna kommer utöver dem:

- **Mantlad kabel överallt utanför skåpet.** Varje kabel är en mantlad, dubbelisolerad typ (kabellistan använder redan bara sådana). Inga enkelisolerade ledare går utanför skåpet eller utrustningens egna kopplingslådor.
- **Inre skydd över 400 V-halvan.** En klar polykarbonatskiva bakom dörren täcker omriktarens plintar, dvärgbrytare och kontaktorer, med urtag bara för brytarnas vred. Med dörren öppen kan du manövrera brytarna men inte röra något spänningssatt. Lås huvudbrytaren i frånläge innan du tar av skivan.
- **Beröringsskyddade delar.** Använd bara plintar, brytare och kontaktorer i IP20 (beröringsskyddade), och montera plintskydden som följer med K1, K2a–K2c, KF och omriktaren.
- **Genomföringar vid varje plåtkant.** Överallt där en kabel går genom metall (mellanväggen, flänsplåtarna, montageskenor) går den genom en förskruvning eller gummigenomföring, aldrig över en bar kant.
- **Plastförskruvningar där ingen skärm kläms.** Alla förskruvningar utom motorkabelns EMC-förskruvning är av plast.
- **24 V-sidan är klenspänning med skyddsisolering (SELV).** 24 V DC-aggregatet och 24 V AC-transformatorn måste vara av skyddsisolerande typ (EN 61558-2-6 eller märkta klass II), så att ett fel i dem inte kan lägga 230 V på givar- och brytarkablarna.
- **En 300 mA jordfelsbrytare för brandskydd behövs inte.** Skåpet är av stål, varje krets har egen dvärgbrytare, och kablarna är dimensionerade för sina säkringar.

## Kabelgenomföringar i propanlådan

Sju kablar går in i lådan, alla genom en flänsplåt högt upp på sidan mot elskåpet, var och en i sin egen IP68-förskruvning, och varje kabel går obruten från sin enhet inuti till en plint i ett skåp utanför. Det finns inga skarvar, plintar eller kontakter inuti.

| Kabel | Enhet inuti | Förskruvning |
| --- | --- | --- |
| W02 motor | Kompressor | EMC-förskruvning av metall M20 (t.ex. Lapp SKINTOP MS-SC-M BRUSH), skärmen klämd 360° |
| W10 säkerhetskedja | HP- och LP-pressostat, hetgastermostat | Metallförskruvning M20 (SKINTOP MS-M) |
| W11 EEV-spole | DPF-spole | Delbar förskruvning eller M16 plast (trä kabeln inifrån; ingen kontakt eller skarv inne i lådan) |
| W12, W13 tryckgivare | Tryckgivare för sug och hetgas | M16 plast (SKINTOP ST-M) var |
| W14 NTC (2 kablar) | Temperatur på suggas och hetgas | M12 eller M16 plast var |

- **Varför detta räcker.** Lådan har svagt undertryck så fort fläkten går, så luft läcker *in* genom varje springa, inte gas ut. Förskruvningarna håller läckan liten så att flödesvakten och spoltiden fortsätter att gälla.
- **Gas längs kabeln.** Gas kan krypa inne i en kabelmantel. Använd runda kablar med fyllda kärnor, och täta i skåpänden var och en av de 7 kablarna med krympslang med lim där manteln slutar, före förskruvningen.
- **Flänsplåt:** en separat plåt med egen packning, skruvad i lådan, så att du kan skruva loss den med alla kablar kvar när en modul tas ut. Plugga oanvända hål med en IP68-plugg.
- **Kompressorns kopplingslåda:** använd tillverkarens lock, packning och kabelförskruvning, och stäng den helt. Det är den enda platsen inuti där 400 V är blottad; kontrollera dess klassning med Hawco när du köper kompressorn.
- **Givare och brytare sitter där de monterats.** Klamra kablarna i skenramen var 300 mm med gummiklädda klammer, borta från hetgasröret, så att vibrationer inte kan nöta igenom manteln.
- **Prov:** håll en rökpenna eller rökelse vid varje förskruvning med fläkten igång. Röken ska dras in.

## Inköpslista

Elens delar hamnar på ungefär 14 500–26 500 kr (skåpet och tryckgivarna är de stora posterna), utan omriktaren, EEV-regulatorn och pumparna som redan finns i huvudstycklistan. Priserna är grova uppskattningar ur minnet, inte offerter; kontrollera dem på Prisjakt.

| Del | Exempel | Antal | Var (inte Ahlsell) | Ungefärligt pris (kr) |
| --- | --- | --- | --- | --- |
| Huvudbrytare, 4-polig 25 A, dörrkopplad med låsbart vred | ABB OT25 + dörrvredssats, eller Schneider VCF | 1 | Elektroimportören, Automationsdirekt | 400–800 |
| Jordfelsbrytare typ A 30 mA 4-polig + dvärgbrytare (3p C16, 3p C10, personskyddsbrytare 1p+N C10) | Schneider / ABB / Hager | 1 sats | Elektroimportören, Automationsdirekt | 900–1 500 |
| Kontaktor K1, 3-polig AC-3 9 A, spole 24 V DC, 3 NO hjälpkontakter (inbyggd 1 NO + frontblock 2 NO) | ABB AF09 + CA4-block, eller Schneider LC1D09BD + LADN20 | 1 | Automationsdirekt | 400–700 |
| Modulkontaktorer K2a–K2c, 2-poliga AC-1 20–25 A, spole 24 V AC/DC (ersätter den enda K2) | ABB ESB20-20N-01 / Hager ESC225-typ | 3 | Automationsdirekt, Elfa | 900–1 500 |
| Termostatisk blandningsventil på varmvattnet ut, 35–60 °C, DN20 | ESBE VTA 322 / VTA 522 | 1 | VVS-webbutik, Prisjakt | 500–1 000 |
| Backventil i värmepumpens retur från tanken | valfri DN25 mässing | 1 | VVS-webbutik | 100–200 |
| Radiatorshunt: 3-vägs blandningsventil + 24 V 3-punktsställdon | återanvänd den gamla värmepumpens shunt för Kurva 2 om den passar, annars ESBE VRG131 DN25 + ARA643 | 1 | VVS-webbutik, Prisjakt | 0–3 000 |
| Radiatorpump | återanvänd den gamla värmepumpens värmebärarpump om den går att ta loss, annars Grundfos ALPHA2 GO / UPM3 25-60 | 1 | VVS-webbutik, Prisjakt | 0–2 500 |
| Gränssnittsrelä K3 till radiatorpumpen, spole 24 V, kontakt 230 V 10 A, DIN | Finder 38 / 22.21-klass | 1 | Elfa, Automationsdirekt | 100–250 |
| 16-kanals 24 V relämodul på I2C (typ XL9535, adress 0x20), växlande kontakter på minst kanal 1, 2 och 11 | valfri, DIN-hållare | 1 | Elfa, Automationsdirekt | 400–800 |
| Gränssnittsrelä K5 för utedelens fläkt, spole 24 V, kontakt 230 V 10 A, DIN | Finder klass 38 / 22.21 | 1 | Elfa, Automationsdirekt | 100–250 |
| Servicebrytare vid utedelen, 2-polig, låsbar, IP65 | valfri | 1 | Elektroimportören | 150–300 |
| Poolventil: 3-vägs motorkulventil, L-borrad, DN25, 24 V DC, 3-tråds (med ändlägesbrytare om det erbjuds) | Tonhe T25-B3-serien, t.ex. A150-T25-S3-B | 1 | se docs/sv/BOM.md | cirka 1 000 |
| Flödesvakt för poolsidan, paddeltyp, G1 | valfritt märke, 24 V-kontakt | 1 | VVS-/poolwebbutik | 300–700 |
| 2 extra DS18B20-givare med dykfickor (poolvatten in, växlarens primärretur) | — | 2 | Elfa, Kjell | 100–200 |
| Temperaturstyrd säkerhetsventil på tankens värmesida (valfritt tillägg) | 90–95 °C / 3 bar, G¾ | 1 | VVS-webbutik | 300–600 |
| Relä KR, 24 V DC, 4 växlande (håll, STO, SEC611 drift, ledig), på DIN-sockel | Finder 55.34 + sockel 94.04 | 1 | Automationsdirekt, Elfa | 150–300 |
| Transientskydd till KR, KF, K2a–K2c, K3, K4 (instickmoduler med diod eller varistor) | passande varje kontaktor/relä | 7 | Automationsdirekt, Elfa | 200–400 |
| 1-wire-master, 8 kanaler, I2C, DIN eller litet kort (A6) | Maxim/Analog DS2482-800-modul | 1 | Elfa, AliExpress | 100–300 |
| Andra RS485-porten för läckagesensorn (A7): I2C dubbel-UART + RS485-transceiver med automatisk riktning | DFRobot DFR0627 (WK2132, ESPHome `wk2132_i2c`, I2C-adresser 0x70–0x73) + en 3,3 V TTL–RS485-modul med automatisk riktning (klass MAX13487) | 1 + 1 | Elfa, DFRobot, AliExpress | 150–350 |
| Kontaktor KF med brytande huvudpoler, spole 24 V DC, 4-polig 2 NO + 2 NC, NC-polerna klassade för fläktmotorn och dess startström | Schneider LC1D098BD-klass (kontrollera NC-polernas motorklassning) | 1 | Automationsdirekt | 500–900 |
| Propansensor för läckage, infraröd, RS485 | Winsen ZRT510E-R290 (eller ZRT510, R290-versionen), med sin 5-poliga XH-kabel | 1 | Winsens egen webbutik (cirka $34 styck, skickar till Sverige med DHL/FedEx), Alibaba | 600–1 000 (levererad, inkl. frakt och moms) |
| 5 V DC-aggregat, DIN, till läckagesensorn | Mean Well HDR-15-5 | 1 | Elfa, Automationsdirekt | 150–250 |
| Säkringshållare + 0,5 A-säkring till sensorns matning | DIN-säkringsplint 5×20 | 1 | Elfa | 50–100 |
| Analogt ingångskort A8: ADS1115 16-bitars, 4 ingångar, I2C 0x48, matat med 3,3 V; plus motstånd 2 × 10 kΩ och 2 × 22 kΩ (1 %) till spänningsdelarna och 10 kΩ (1 %) till NTC:n | Adafruit 1085 eller kopia | 1 | Elfa, Kjell, AliExpress | 80–250 |
| Gränstermostat B7, anliggande, 60 °C, automatisk återställning, kontakt för 24 V, till radiatorernas framledningsrör | Honeywell / Jumo / ESBE, anliggande typ | 1 | VVS-butik, Elfa | 150–350 |
| Gastät kabelförskruvning till sensorkabeln | M16 med tätningsinsats, plast eller förnicklad mässing | 1 | Elfa | 30–80 |
| 24 V DC-nätaggregat, 100 W, DIN (motorkulventilerna behöver det extra) | Mean Well HDR-100-24 | 1 | Elfa, Kjell, Automationsdirekt | 400–600 |
| 24 V AC-transformator klass II, 30 VA (ställdon för utedelens förbikoppling och radiatorshunten) | valfri skyddstransformator | 1 | Elfa | 200–400 |
| Sanhuas superkondensatormodul till SEC611 | SP02, 10680004702 | 1 | Sanhuas EU-återförsäljare (t.ex. BRGroup, LT) | 400–800 (uppskattning) |
| Energimätare, 3-fas Modbus (tillval) | Eastron SDM630-Modbus | 1 | Elfa, Amazon.se | 900–1 300 |
| HP-pressostat, manuell återställning, tät, R290-godkänd | Danfoss ACB-serien (bekräfta kod) | 1 | Refrico, Kruff | 500–1 000 |
| LP-pressostat, automatisk återställning, tät, R290-godkänd | Danfoss ACB-serien (bekräfta kod) | 1 | Refrico, Kruff | 500–1 000 |
| Hetgastermostat 120 °C, tät bimetall, klämmontage | Sensata/Klixon hermetisk skivtyp | 1 | Refrico, Elfa | 200–400 |
| Differenstryckvakt för luftflödet, 20–300 Pa, ställbar | Huba Control 630 / Siemens QBM81 | 1 | Elfa, Automationsdirekt | 400–900 |
| Strypfläns till Ø160 friskluftskanal: 1,5–2 mm stål eller aluminium, skarpkantat hål 125 mm, mellan två kanalskarvar, plus 2 tryckuttag och slang | egentillverkad eller plåtslagare | 1 | Biltema, lokal butik | 100–200 |
| Elpatronens överhettningsskydd, manuell återställning \~90 °C (ofta i elpatronen) | med elpatronen | 1 | VVS-webbutik | 0–300 |
| Tryckgivare: sug 0–20 bar (HC) och hetgas 0–34,5 bar | Sanhua YCQB02H01 (HC) eller YCQB02H18 (HC, 4,9 m kabel), och YCQB04H50 | 2 | Sanhuas EU-återförsäljare | 600–1 200 (uppskattning) |
| Temperaturgivare: NTC för suggas (Sanhua NTC2A1) och hetgas (högtemperatur-NTC eller PT1000) | Sanhua / valfri | 2 | Sanhuas EU-återförsäljare, Elfa | 200–500 |
| 24 → 5 V DIN-omvandlare G4 till hetgastryckgivaren | valfri | 1 | Elfa | 100–200 |
| Kylflänsfläkt, 120 mm, 24 V DC, med fingerskydd | ebm-papst 4414 F / Sunon | 1 | Elfa, Kjell | 150–350 |
| Vattentäta DS18B20-givare + dykfickor | valfria | 10 (en inne i skåpet; tank topp/mitt/botten och shuntens framledning bland dem) | Kjell, AliExpress | 200–400 |
| Varmvattenventil: 3-vägs motorkulventil, samma som poolventilen | Tonhe T25-B3-serien, t.ex. A150-T25-S3-B | 1 | se docs/sv/BOM.md | cirka 1 000 |
| Kabelförskruvningar: 2 metall M20 (1 EMC), 5 plast M16 + pluggar + flänsplåt | Lapp SKINTOP | 1 sats | Elfa, Automationsdirekt | 400–800 |
| Kablar W01–W28 | se kabellistan och wiring/README.md (W20 nu 4 CAT6-slingor, W23 med 3 par) | \~70 m | Elektroimportören, Elfa | 2 500–4 000 |
| Jordskena, jordflätor, rörklämmor, kabelskor, tandade brickor | valfria | 1 sats | Elektroimportören, Biltema | 300–500 |
| DIN-skena, plintar, ändhylsor, märkning, kabelrännor | Phoenix / Wago | 1 sats | Automationsdirekt | 500–900 |
| Elskåp, stål IP55–66, cirka 600 B × 800 H × 250 D, med montageplåt | Eldon MAS / Rittal AX-klass | 1 | Elfa, Automationsdirekt | 2 500–4 500 |
| Mellanvägg: 1,5–2 mm förzinkad stålplåt, bockad till ett L, skruvad i montageplåten; 1 genomföring/förskruvning i den | tillkapad efter mått | 1 | lokal plåtslagare, Biltema | 100–300 |
| Flänsplåtar till skåpets botten (2, en per halva) + förskruvningar till cirka 16 kablar | Lapp SKINTOP | 1 sats | Elfa, Automationsdirekt | 300–600 |

NORVI ESP32, omriktaren Coolvert, regulatorn Sanhua SEC611-R6, DPF-ventilen och spolen, pumparna och ejektorfläkten finns i huvudstycklistan. Beställ regulatorn i **-R6**-version (Modbus) och tryckgivaren av typen **YCQB** (spänning): SEC612 är 4–20 mA-versionen.

## Öppna frågor och kontroller före spänningssättning

**Öppna frågor**

- [ ] Storlek på husets huvudsäkring och ledig plats i elcentralen: avgör 16 A eller 20 A för matningen. Kontrollera också att matningens säkring inte sitter bakom en gemensam jordfelsbrytare typ A (se "Ingen jordfelsbrytare på kompressorgruppen").
- [ ] Coolverts märkdatatabell (användarguiden avsnitt 7.2): exakt ingångsström och säkring för 14 A-modellen.
- [x] Har Coolvert ett läge för stilleståndsvärmning (DC) av kompressorn, eller behövs en vevhusvärmare? Besvarat 26 dec 2026: ingen värmare. Omriktarens värmning kräver sluten STO (inte tillåtet vid stillestånd), och SCI:s datablad kräver ingen vid den här fyllningen; en mjuk start efter långa stopp används i stället (krets B).
- [ ] Exakta koder för pressostater från Danfoss ACB (eller annat) med R290-godkännande och rätt börvärden (HP cirka 27 bar(g) manuell återställning, LP 1,5 bar(g)).
- [ ] Klassning och förskruvningsstorlek för kompressorns kopplingslåda (fråga Hawco i samband med beställningen av APB42).
- [ ] SEC611-R6-manualen: plintlista, Modbus-hastighet/-format och registerkarta, om den har en ingång för drift/stopp, och spolens ledarfärger.
- [ ] Bekräfta storleken på DPF 2.0C med Sanhuas kapacitetstabell för R290 eller återförsäljaren (Sanhuas katalog 2026 anger cirka 15 kW vid 5/38 °C, kontrollerat 24 dec; maskinen på 8 kW behöver cirka 1,5–7,5 kW förångareffekt, så storleken är rätt).
- [ ] Inverteks ritning för genomföringsmontage av frame 2 med kylfläns: exakt håltagning, packning och hur långt flänsarna sticker ut bakåt (tillverkarens STEP finns i cad/vendor).
- [ ] Efter den första långa varmvattenkörningen: läs omriktarens kylflänstemperatur (P0-21) och givaren i skåpet, och kontrollera att fläktens tillslag vid 55 °C är rätt.
- [ ] Ackumulatortank (inte köpt än): se "Krav på tanken" under "Tanken". Kontrollera elpatronens elementspänning (230 V var, kopplade med N, eller 400 V triangel), att den sitter lågt i tanken, om dess termostat går till 75–80 °C, och om dess överhettningsskydd bryter strömmen till elementen direkt.
- [ ] Energistyrningens firmware: lägg till ett brytar-id per flexibel last av Shelly-typ och skicka om lägena vid varje avläsning; lägg till elpatronens tre steg i listan över flexibla laster (prioritet efter poolvärmepumpen).
- [ ] Poolens värmeväxlare (på väggen ovanför poolpumpen): storlek, plattmaterial (klor på poolsidan), anslutningar och kabelavståndet från skåpet (10 m antaget för W25 och 1-wire-grenen); hur många kW den släpper igenom vid 38 °C framledning (avgör hur mycket av dumpen på 9–10 kW poolen kan ta); om den gamla värmepumpens shuntventil för Kurva 2 och dess motor kan återanvändas som radiatorshunt (motor för 24 V eller 230 V), och om den gamla värmepumpens värmebärarpump går att ta loss.
- [ ] APB42:s arbetsområde: högsta tillåtna förångningstemperatur (bestämmer gränsen på 18 °C köldbärare in för utedelen).
- [ ] Läckagesensor: be Winsen om databladet för ZRT510E-R290 vid beställning (den offentliga manualen gäller ZRT510; E-versionen anger strömmar vid 5 V och 12 V). Bekräfta baudhastighet, förinställd larmnivå för R290 och att registerkartan är densamma.
- [ ] Ejektorfläkt: modell och effekt när provuppställningen har avgjort det. Utan rutinmässig vädring går den bara 1 minut i veckan och vid larm, så dess årliga gångtid är mycket kort.

**Kontroller före första start** (i den här ordningen)

0. **Innan någon propan finns i byggnaden:** täta det gamla öppna ventilationsröret från värmepumpsrummet till övervåningen gastätt (lock eller propp, silikon). Bygg sedan ejektorn och prova den på den tomma lådan: mät flödet genom strypflänsen med en luftflödesmätare, med de verkliga kanalerna och intaget utifrån monterade. Den måste nå cirka 365 m³/h för 400 g fyllning (minst börvärdet plus 5 %). Om den inte räcker, byt fläkt eller munstycke, eller gå över till en ATEX-fläkt, innan du går vidare. Prova lådans skarvar med rök medan ejektorn går: röken måste dras in överallt.
1. Med alla dvärgbrytare av: genomgång från varje metalldel till jordskenan under 1 Ω, antecknat.
2. Isolationsprov av 400 V-kretsarna, med omriktaren bortkopplad (en isolationsprovare kan skada den).
3. Bara 24 V: öppna varje säkerhetsbrytare för hand (eller dra ur dess ledare) och kontrollera att K1 faller och fläkten startar. Stoppa sedan ESP32:an och kontrollera att fläkten startar.
4. Luftflöde: kontrollera att vakten visar "ingen luft" med fläkten av. Kör fläkten, mät flödet med en luftflödesmätare, och ställ vakten på värdet för fyllningen på märkskylten plus 5 % (400 g: 316 m³/h, cirka 53 Pa). Blockera sedan intaget och kontrollera att fläktprovet underkänns och spärrar; upprepa med utloppet blockerat.
5. Modbus: läs omriktaren, SEC611 och mätaren från Home Assistant innan kompressorn någonsin går. Läckagesensor: kontrollera att den visar nära 0 % LFL och "mäter". Håll gas från en otänd tändare vid den och kontrollera att fläkten startar, att kompressorn spärras och att Home Assistant meddelar dig. Dra sedan ur dess säkring och kontrollera att ESP32:an larmar inom 5 s, kör fläkten och låter den gå tills sensorn är tillbaka.
5a. Motorkulventiler: slå relämodulens kanal 1 och 2 på och av, och kontrollera att varje ventil vrids helt på cirka 5 s och stannar av sig själv. Dra ur relämodulens matning och kontrollera att båda ventilerna går till viloläget (tankens mitt, radiatorer). Vrid var och en för hand med handmanövreringen och tillbaka.
5b. Solelpatron: skicka de tre stegkommandona för hand (ett anrop från webbläsaren till ESP32:an, som energistyrningen skulle göra), kontrollera att K2a–K2c drar; sluta skicka och kontrollera att alla tre faller inom 2 minuter; värm tankens toppgivare över 52 °C (varmt vatten) och kontrollera att värmepumpen vägrar en varmvattenladdning, sedan tankens bottengivare över 45 °C och kontrollera att den vägrar all laddning. Radiatorshunt: stega den öppen och stängd från ESP32:an, och värm givaren på shuntens framledning över 60 °C och kontrollera att shunten stänger och larmar. Prova blandningsventilen vid en kran: högst 58 °C.
6. SEC611: kör ventilen öppen och stängd med kretsen fortfarande tom och lyssna på att den stegar. Dra ur 24 V och kontrollera att SP02 stänger den.
7. Jordfelsbrytare: tryck på varje provknapp. Mät slingimpedansen till jord vid omriktarens ingångsplintar: under cirka 1,4 Ω, annars behöver kompressorgruppen en jordfelsbrytare ändå.
8. Först därefter: fyll köldmedium och gör första starten vid lågt varvtal, och håll koll på överhettning och hetgastemperatur.

## Källor

- [NIBE F1255 installatörsmanual](https://installer.nibe.eu/download/18.c2951eb1802fcbf62d1b078/1652175332460/IH%20F1255.pdf): dvärgbrytare med C-karakteristik; egen jordfelsbrytare bara om byggnaden har en
- [Winsen ZRT510E-R290 produktsida](https://www.winsen-sensor.com/product/zrt510e-r290.html): NDIR, 0–100 % LFL, larm 10 % LFL, svarstid < 15 s, > 15 år, IEC/UL 60335-2-40:2022
- [Winsen ZRT510 manual](https://www.winsen-sensor.com/d/files/manual/zrt510.pdf): 5,0 ± 0,1 V, RS485 Modbus RTU 2400 8N2, adress 1, register 0x0110–0x014F, felbitar
- [Danfoss DST G290 datablad](https://assets.danfoss.com/documents/latest/566278/AI545926476766en-000102.pdf): alternativ med larmrelä, 15 % LFL, 24 V
- [ABB:s vanliga frågor om jordfelsbrytare](https://new.abb.com/low-voltage/sv/produkter/normprodukter/jordfelsskydd/jordfelsbrytare-vanliga-fragor): kravet på jordfelsbrytare i SS 436 40 00 utg. 4 omfattar belysning, allmänna uttag, utomhusuttag ≤ 32 A
- [Optidrive Coolvert User Guide V2.01](https://www.invertekdrives.com/downloads/Optidrive%20Coolvert%20User%20Guide%20V2.01.pdf): styrplintar 1–11, STO, jordfelsbrytare typ B, skärmad motorkabel ≤ 10 m
- [Optidrive Coolvert specifikation](https://invertekdrives.com/coolvert/specification): frame 2 400 V, 0140 = 5,5 kW / 14 A
- [Sanhuas standardkatalog 2026](https://refindustry.com/wp-content/uploads/2026/11/standard-catalogue-2026-ca-std-en-r2611-pdf-1794301610.pdf): DPF-ventiler (säte, Kv, spole), SEC61-regulatorer (-R6 = Modbus, 24 V, ≥ 15 VA), superkondensatorn SP02, tryckgivare YCQB
- (gammalt val) [Carel EVD-katalog](https://www.carel.com/documents/10191/0/EVD+Drivers+-+catalogue/e90c4882-5e6c-4278-9ab9-978aa6a6a429): 24 V-matning, ingångar S1–S4, Modbus-kodens siffra 2 = universella ventiler, 5 = bara Carel-ventiler, Ultracap
- [Danfoss EKE 1A installationsguide](https://assets.danfoss.com/documents/401666/AN232086439413en-000706.pdf): ETS 6 kopplad bipolärt (orange, gul, röd, svart; grå används inte), bara CAN
- [Danfoss ETS 6 spole 034G5150](https://store.danfoss.com/en/p/034G5150): 12 V DC, 3 m kabel, IP66
- [ESBE ARA600 3-punkts datablad](https://www.esbe.eu/storage/C9F66B758B38304CDC71759D6A7C1C8A89C4E6F5183C88649F42C7A4A9E3DF26/5d7f404629f74de981f40eadcfbf43a0/pdf/media/d006f10998b94e8bb0bfcdbcf145348f/ESBE%20ARA600%203p_en_L_LR.pdf): 24 V-modeller ARA643/653/654/663/664/673
