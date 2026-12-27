# 8 kW bergvärmepump med R290 – dimensionering v1

> **Kontrollerat 24 dec 2026:** siffrorna har räknats om, se [calculation-check.md](calculation-check.md). Uppskattningen av fyllningen och växlarnas ytor nedan är rättade; varmvatten till 60 °C går inte att nå vid 65–80 rps. Ändrade inställningar: tankstopp 57 °C med långsam avslutning, överhettning 5 K vid alla varvtal, torkfilter DML 033s.

## Senaste besluten (9 dec 2026, eftermiddag)

De här gäller före äldre text längre ner där de två skiljer sig åt.

**Fläktens varvtal, ändrat 9 dec:** fläkten står normalt stilla. Den kör en spolning på 5 minuter varje timme och före varje kompressorstart, så att en långsam läcka aldrig kan byggas upp; det räcker med cirka 19 g propan för att göra lådan på 0,5 m³ brännbar. Den startar och går upp till minst 400 m³/h när kretsen själv visar en läcka, så det finns fortfarande ingen gasdetektor:

- **Brott:** trycket på någon av givarna faller snabbare än cirka 0,5 bar/s, i drift eller stillastående.
- **Stillestånd:** tryck under mättnadstrycket vid lådans temperatur, vilket betyder att ingen vätska är kvar.
- **LP-pressostaten löser ut:** också hårdkopplad till boost-ingången, så att boosten fungerar även om styrningen har kraschat.
- **Långsam förlust:** drift med EEV helt öppen, hög överhettning och sjunkande underkylning. Det ger ett servicelarm, inte en boost.
- **Varje fel:** ett fel i styrningen eller en tryckgivare, och spänningstillslag, ger 100 %.

Differenstryckvakten bevisar luftflödet vid varje spolning, och ett underkänt prov spärrar kompressorn. Observera att IEC 60335-2-40 inte godtar tryckbaserad läckagedetektering i stället för en köldmediedetektor. Det här är vårt eget val för ett hemmabygge, inte en certifierad lösning.

- **Ingen gasdetektor: passiv säkerhet.** En ATEX-fläkt (zon 2, II 3G, IIA) går hela tiden. Den drar in uteluft i lådans överkant och blåser ut vid golvet till det fria genom kanaler på Ø160. Luftflödet är minst 400 m³/h för en fyllning på 500 g (30 × fyllning / LFL, se Säkerhetspunkter för A3); en fyllning på 350 g kräver cirka 280 m³/h. En differenstryckvakt bevisar luftflödet. Den är kopplad i serie med HP- och LP-pressostaten och hetgastermostaten till spolen i huvudkontaktorn K1: ingen programvara och inget säkerhetsrelä i kedjan.
- **Inga tändkällor i lådan.** Använd bara täta, A3-godkända pressostater och hetgastermostat. Fläkten är ATEX-klassad, eller har sin motor utanför luftströmmen. Ett brott kan kortvarigt göra insidan brännbar oavsett luftflöde, så den här regeln är det verkliga skyddet.
- **Uteluft, inte rumsluft.** Rumsluft vid 400 m³/h skulle kosta cirka 3 kW värme. Med uteluft ska kondensorn och vattenslangarna isoleras (19 mm) och styrningen köra värmebärarpumpen då och då när intagsluften är under 0 °C. Fläktens drift kostar cirka 40–80 W, eller 350–700 kWh per år.
- **Varmvatten: ingen legionellacykel varje vecka.** Tankvattnet används hela tiden. Kompressorn laddar till ett stopp vid 57 °C (24 dec 2026, var 60 °C) och saktar ner från 50 °C. Värm en gång till 65 °C med elpatronen efter lång frånvaro. Elpatronen är en reserv.
- **Tank: billig eller begagnad duger** om den har en slinga på minst 1,5–2,0 m², G1-anslutningar till slingan, minst 9–10 bar på tappvattensidan och en givarficka. En muff för elpatron är bra att ha.
- **Ramar: skruvad montageskena, ingen svetsning.** Alla ramar, även hydronikens, använder skena 41×41 eller 41×21 med standardbeslag och gummiklädda klammer (tabellen nedan).
- **Lådans plåtar.** 1,5–2 mm förzinkat stål, tillkapat och skruvat var 150 mm eller tätare i en kantram av L-profiler 30×30×3 med 3-vägs hörnskarvar, över packning av NBR- eller neoprencellgummi (inte EPDM, som sväller av propan). Använd nitmuttrar M6 på servicepanelerna fram och i taket, och en jordfläta på varje panel. Prova med fläkten igång: minst 20–50 Pa under rummet, plus ett rökprov.
- **Skåp.** DIN-lådor av plast i IP65 och en NORVI ESP32 som styrning. Behåll en rätt klassad K1, en låsbar huvudbrytare, omriktarens EMC-filter och en skärmad motorkabel.

| Användning | Standarddel | Exempel på källa |
| --- | --- | --- |
| Ramar, stöd för plattvärmeväxlare, upphängning | Montageskena 41×41 och 41×21, 2,5 mm | [fischer FUS 41/2.5, 2 m, Alternate.de](https://www.alternate.de/fischer/Montageschiene-FUS-41-2-5-Verbinder/html/product/1862410), €53,90 |
| Skarvar | 90° vinkelbeslag, 3-vägs hörnbeslag, skenmuttrar M8/M10 | fischer FMA, FCN Clix ([Fabory](https://www.fabory.com/en_NL/Fasteners/Washers-and-Rings/Adjusting-rings/c/011001?page=4)) |
| Stolpfötter | bottenplatta för montageskena | [Unistrut P2072, RS](https://at.rs-online.com/web/p/grundplatten/0767416), €38 |
| Rörklammer | gummiklädda, M8-muff, 10–12, 15–19, 25–28 mm; torkfilter 54–59 mm | [Gelia Jirva 231, Hornbach](https://www.hornbach.se/p/rorklammer-gelia-jirva-231-25-28-mm-m8-gummikladd-3793593/12468097/), 24 kr; fischer FRS |
| Plattvärmeväxlare | hylla av montageskena + EPDM-remsa under, två skenor och två M8-stänger på halva höjden; eller Danfoss M8-bultar på baksidan (på begäran, [datablad](https://assets.danfoss.com/documents/162764/AI364314757131en-000101.pdf)) | skendelar |
| Hydronikens rör | gängstång M10 från de övre skenorna | valfri järnhandel |
| Expansionskärl | kärltillverkarens väggfäste med band | med kärlet |
| Utedel | markstativ för luftvärmepump, 400 högt, fötter 450–775 isär, 120 kg | [Bauhaus 1529363](https://www.bauhaus.se/markstativ-till-luftvarmepump-svart), 629 kr |

## Sammanfattning

Använd **APB42FAAMT**: den ger 8 kW vid cirka 66 rps vid B0/W35 och cirka 78 rps vid B0/W55, medan APB33 behöver 84–98 rps för samma värme och saknar marginal för kall köldbärare eller snabb varmvattenladdning. Alla siffror nedan kommer från en CoolProp-modell som kalibrerats mot SCI:s egna märkpunkter i databladet; de är uppskattningar som ska kontrolleras på den färdiga maskinen.

| Resultat | Värde (APB42, 8 kW värme) |
| --- | --- |
| Varvtal för 8 kW, B0/W35 · B0/W45 · B0/W55 | 66 · 72 · 78 rps |
| COP B0/W35 · B0/W45 · B0/W55 (bara kompressor + omriktare) | 4,5 · 3,2 · 2,4 |
| Lägsta värmeeffekt (15 rps, B0/W35) | 1,75 kW |
| Köldmediets massflöde vid 8 kW | 21–22 g/s |
| Köldbärarflöde (ΔT 3 K) · vattenflöde (ΔT 5 K) | 1,9 m³/h · 1,4 m³/h |
| Rör: sug · hetgas · vätska | 5/8" · 3/8" · 5/16" |
| Uppskattad R290-fyllning | 210–430 g, börja på 300 g, stoppa vid 400 g |

Fyra ändringar av grundkraven, godkända 9 dec 2026. Avsnitten om rör, el och stycklista är ritade efter de här värdena:

1. **Gräns för hetgastemperatur.** SCI:s datablad begränsar hetgasen till 115–120 °C, inte 135 °C. Ställ den hårdkopplade termostaten på 120 °C eller lägre.
2. **Legionellacykeln på 65 °C** ger hetgas på ungefär 113–126 °C, precis vid eller över den gränsen. Steget till 65 °C varje vecka ströks 9 dec; för en enstaka uppvärmning till 65 °C efter lång frånvaro, använd elpatronen.
3. **Köldmedievolym i växlarna under 0,6 L** går bara att nå med asymmetriska plattor gjorda för R290 (till exempel Danfoss H62L/H39L); standardstorlekarna B8T/B12 vid 8 kW hamnar på 0,8 L eller mer per sida.
4. **Hållfasthetsprovet på 32–35 bar** får inte nå sugtryckgivaren, LP-pressostaten eller kompressorn över dess klassning på 31,5 bar(g): stäng av eller ta bort dem först.

Loggade köldbärardata från den gamla värmepumpen (2,5 år) visar att borrhålet får ont om effekt under kalla veckor, inte om lagrad värme. Köldbärare in når cirka −3,5 till −4 °C efter en vecka med nästan oavbruten drift. Förvärmaren utomhus kan inte hjälpa de veckorna, men den kan stå för ungefär 15–45 % av årets bergvärme på våren och hösten. Att vidga köldbärarens dimensionerande golv till −5 °C in / −8 °C ut är den realistiska lösningen; APB42 når fortfarande 8 kW där.

## Dimensioneringspunkter och antaganden

Dimensioneringspunkten är köldbärare 0 °C in / −3 °C ut och vatten 30/35 °C, med kontroller över hela arbetsområdet (köldbärare +2 till −5 °C in och ner till −8 °C ut, ett golv som bestämdes 9 dec 2026 från den gamla värmepumpens driftdata; radiatorer 40/45 °C, varmvatten till 60 °C, legionella 65 °C).

| Punkt | Köldbärare in/ut °C | Vatten ut °C | Förångning °C | Kondensering °C |
| --- | --- | --- | --- | --- |
| B0/W35 (golvvärme, dimensionerande) | 0 / −3 | 35 | −6 | 37 |
| B0/W45 (radiatorer 40/45) | 0 / −3 | 45 | −6 | 47 |
| B−3/W35 (kallt borrhål, senvinter) | −3 / −6 | 35 | −9 | 37 |
| B0/W55 | 0 / −3 | 55 | −6 | 57 |
| Varmvatten, tank cirka 57 °C (slutet av laddningen, 25–30 rps) | 0 / −3 | \~60 | −6 | 63 |
| Legionella, tank 65 °C | 0 / −3 | \~65 | −6 | 68 |

Antaganden (alla märkta som sådana där de används):

- Överhettning 5 K, underkylning 3 K, 3 K mellan förångningstemperatur och köldbärare ut, 2 K mellan kondenseringstemperatur och vatten ut.
- Kompressorns verkningsgrad är kalibrerad mot SCI:s två publicerade märkpunkter för APB42FAAMT: kyla (7,2/54,4 °C, 60 rps: 7,9 kW, 2,26 kW tillförd) och ARI värmepump (−7/50 °C, 60 rps: 6,2 kW värme, 2,2 kW tillförd). Mellan de punkterna sjunker den volymetriska verkningsgraden från 0,94 till 0,80 och totalverkningsgraden från 0,72 till 0,55 när tryckförhållandet stiger från 3,2 till 4,5. Över förhållandet 4,5 är nedgången extrapolerad (en gissning).
- Verkningsgraden sänks med upp till 15 % under 30 rps och upp till 7 % över 90 rps (en gissning; SCI publicerar inga varvtalskurvor).
- Omriktarens verkningsgrad 97 %. Cirkulationspumpar, styrning och ventilationsfläkten räknas inte in i COP.
- Köldbäraren är 28 % etanol: cp 4,21 kJ/kg·K, densitet 968 kg/m³, viskositet 7,1 mPa·s vid −1,5 °C (CoolProp).
- Rörsträckorna i skåpet är korta: cirka 1,2 m sug, 1 m hetgas, 1 m vätska.

Modellens COP vid stort temperaturlyft är troligen i underkant: kommersiella bergvärmepumpar med R290 uppger oftast bättre siffror för B0/W55, delvis tack vare mer underkylning. Se COP för W55 och varmvatten som ett golv.

## Val av kompressor: APB42FAAMT

APB42 når 8 kW i varje värmepunkt mellan 61 och 83 rps, inom SCI:s område 15–120 rps. Det lämnar utrymme för ett kallare borrhål och för snabbare varmvattenladdning. Den rymmer också mindre olja än APB33 (0,9 L mot 1,4 L). Mindre olja betyder mindre propan löst i oljesumpen, vilket hjälper målet för fyllningen.

| Data (SCI:s datablad) | APB33FAAMT | APB42FAAMT |
| --- | --- | --- |
| Slagvolym | 33 cm³/varv | 42 cm³/varv |
| Varvtalsområde | 15–120 rps | 15–120 rps |
| Olja (PZ46M) | 1,40 L | 0,90 L |
| Värme vid −7/50 °C, 60 rps | 5,1 kW, COP 2,97 | 6,2 kW, COP 2,82 |
| Högsta hetgastemperatur | 115–120 °C | 115–120 °C |
| Kondenseringsgräns | < 82 °C, 31,5 bar(g) | < 82 °C, 31,5 bar(g) |
| Förångningsområde | −30 till +18 °C | −30 till +18 °C |
| Starter | max 10/h, ≥ 3 min av | max 10/h, ≥ 3 min av |
| Vikt med olja | 31,1 kg | 30,3 kg |

Källor: [datablad APB33FAAMT](https://www.hawco.co.uk/product/attachment/APB33FAAMT/33CC_R290_3-Phase_Inverter_Scroll_Compressor_SCI_APB33FAAMT_Datasheet_2024.pdf), [datablad APB42FAAMT](https://www.hawco.co.uk/product/attachment/APB42FAAMT/42CC_R290_3-Phase_Inverter_Scroll_Compressor_SCI_APB42FAAMT_Datasheet_2024.pdf), [Hawcos sida för APB42](https://www.hawco.co.uk/refrigeration/service-components/compressors/42cc-r290-3-phase-inverter-scroll-compressor-10-sc-apb42faamt).

### APB42 i varje dimensioneringspunkt (modell)

| Punkt | rps för 8 kW | Massflöde g/s | Förångareffekt kW | Tillförd el kW | Hetgas °C | Värme vid 20 rps kW |
| --- | --- | --- | --- | --- | --- | --- |
| B2/W35 | 61 | 22,1 | 6,4 | 1,65 | 50–56 | 2,5 |
| B0/W35 | 66 | 21,8 | 6,3 | 1,79 | 52–58 | 2,3 |
| B−3/W35 | 74 | 21,4 | 6,0 | 2,01 | 55–62 | 2,1 |
| B0/W45 | 72 | 21,7 | 5,6 | 2,49 | 70–77 | 2,1 |
| B−3/W45 | 80 | 20,8 | 5,3 | 2,80 | 75–84 | 1,9 |
| B0/W55 | 78 | 21,1 | 4,8 | 3,28 | 89–99 | 2,0 |
| Varmvatten, kondensering 63 °C | 81 | 20,7 | 4,3 | 3,78 | 102–113 | 1,9 |
| Legionella, kondensering 68 °C | 83 | 20,2 | 3,9 | 4,23 | 113–126 | 1,9 |

Hetgasen anges som ett spann: den låga änden antar att 15 % av kompressorns förluster går ut genom skalet, den höga att inga gör det. Vid 15 rps ger APB42 1,5–1,9 kW, under ditt minimum på 2–3 kW, så nedregleringen räcker.

**Varmvatten.** Vid ditt laddningsvarvtal på 65–80 rps ger APB42 6,3–7,7 kW till tanken vid en kondensering på 65 °C i slutet, så en 300 L-tank som värms 40 K tar cirka 2 timmar. Det varvtalet fungerar bara upp till cirka 50–55 °C i tanken: slingans vatten måste vara varmare än tanken, så de sista graderna till 60 °C kräver en långsam kompressor eller elpatronen ([calculation-check.md](calculation-check.md)). Att sänka överhettningen från 5 K till 3 K under laddningen minskar bara hetgastemperaturen med cirka 2 K, så det löser inte legionellaproblemet ensamt.

**El.** Högsta tillförda effekt är cirka 4,2 kW (legionella, 83 rps), ungefär 6,5 A per fas vid 400 V. Begränsa värmeläget till 90 rps i programvaran, för över det ger kompressorn bara mer ljud och sämre verkningsgrad. Coolvert på 5,5 kW (14 A ut, frame 2) klarar detta med marginal ([Coolverts specifikation](https://www.invertekdrives.com/coolvert/specification)). Inverteks publika sidor nämner inte SCI-motorer i det inbyggda kompressorbiblioteket, så bekräfta med Invertek att data för APB42FAAMT är inlagd före beställning.

## COP-uppskattningar

COP vid B0/W35 är cirka 4,5 och sjunker till cirka 2,4 vid B0/W55. Siffrorna omfattar bara kompressor och omriktare. Med ungefär 100–150 W för köldbärar- och vattenpumpar sjunker siffran för B0/W35 till cirka 4,2.

| Punkt | 20 rps (\~2,3 kW) | 30–60 rps | Vid 8 kW |
| --- | --- | --- | --- |
| B0/W35 | 4,1 | 4,5 | 4,5 |
| B−3/W35 | 3,7 | 4,0 | 4,0 |
| B0/W45 | 3,0 | 3,2 | 3,2 |
| B0/W55 | 2,3 | 2,4 | 2,4 |
| Varmvatten, kondensering 63 °C | 2,0 | 2,1 | 2,1 |
| Legionella, kondensering 68 °C | 1,8 | 1,9 | 1,9 |

Den platta mittkolumnen är en svaghet i modellen: SCI publicerar inga varvtalskurvor, så verkningsgraden hålls konstant från 30 till 90 rps. Verkliga scrollkompressorer med inverter är oftast bäst kring 40–60 rps, vilket talar för att gå länge och långsamt. Din gradminutstyrning gör det ändå.

Det som påverkar COP mest är framledningstemperaturen. Varje 10 K lägre kondenseringstemperatur ger ungefär 1 enhet högre COP, så golvvärme på 30/35 °C är värd mycket mer än någon uppgradering av en komponent.

## Dimensionering av värmeväxlare

Kondensorn behöver cirka 0,75–0,9 m² plattyta och förångaren cirka 0,8–1,0 m². Den valda H62L-CZ-30 har 1,74 m² (0,57 L på köldmediesidan) och H39L-EZU-36 har 1,33 m² (0,48 L), så båda är stora nog. För att komma under 0,6 L köldmedievolym per sida vid den ytan krävs en asymmetrisk platta gjord för R290; vanliga symmetriska plattor hamnar över 0,8 L.

| | Kondensor | Förångare |
| --- | --- | --- |
| Dimensionerande effekt | 8 kW (upp till 10 kW vid varmvattenladdning) | 6,3 kW (6,4 kW vid B2/W35) |
| Vätsketemperaturer | Vatten 30→35 °C (även 40→45, 55→60) | Köldbärare 0→−3 °C (även −3→−6) |
| Köldmediets temperatur | Kondensering 37 °C, 2 K skillnad | Förångning −6 °C, 3 K skillnad, 5 K överhettning |
| Medeltemperaturskillnad (tvåfasdelen) | \~4,0 K | \~4,3 K |
| Antaget totalt U-värde (gissning) | 2 500–3 000 W/m²·K | 1 700–2 000 W/m²·K (etanol är trögflytande) |
| Yta som krävs inkl. zon för hetgas/överhettning | 0,75–0,9 m² | 0,8–1,0 m² |
| Mål för tryckfall på vätskesidan | ≤ 20 kPa vid 1,4 m³/h | ≤ 30 kPa vid 1,9 m³/h |
| Mål för tryckfall på köldmediesidan | motsvarande ≤ 0,3 K mättnadstemperatur | motsvarande ≤ 0,5 K mättnadstemperatur |
| Mål för köldmedievolym | ≤ 0,4 L | ≤ 0,4 L |

Varför vanliga plattor missar volymmålet: en SWEP B12 rymmer 0,06 L per kanal ([datablad SWEP B12](https://www.swepgroup.com/content/dam/swep/product-datasheets/SWEP-B12-en.pdf)). Cirka 30 plattor ger 14–15 köldmediekanaler, alltså ungefär 0,85 L. En liten platta i AB8T-storlek rymmer cirka 0,039 L per kanal men behöver 40+ plattor, vilket också blir cirka 0,8 L.

Kandidater som är byggda för liten R290-volym: Danfoss Micro Plate **H62L-CZ** (kondensor, asymmetrisk) och **H39L-EZU** (förångare), som Danfoss marknadsför med cirka 20 % mindre fyllning ([Danfoss om plattvärmeväxlare för R290](https://www.danfoss.com/en-gb/about-danfoss/news/dcs/optimized-and-ultra-safe-brazed-plate-heat-exchangers-for-r290-from-danfoss-lower-refrigerant-charge-and-higher-heat-transfer/)). SWEP:s asymmetriska serier är alternativet. Det slutliga antalet plattor måste komma från de kostnadsfria valverktygen (Danfoss Hexact, SWEP SSP) med effekterna i tabellen; U-värdena ovan är gissningar.

Andra regler för plattorna:

- Tryckklass PS på minst 30 bar(g) på köldmediesidan i båda växlarna, eftersom förångaren får högsidans tryck vid stillestånd en varm dag och under hållfasthetsprovet.
- Montera båda lodrätt, med köldmediet i motström. I kondensorn går köldmediet in upptill; i förångaren går det in nertill.
- Använd en fördelarinsats i förångaren om tillverkaren erbjuder en. Dålig fördelning visar sig som pendlande överhettning vid lågt varvtal.
- Frysskydd är inget problem på köldbärarsidan med 28 viktprocent etanol (fryspunkt cirka −18 °C; 28 volymprocent bara cirka −14 °C, så mät den). På vattensidan kan kondensorn frysa om EEV översvämmar den i ett omvänt läge eller avfrostningsläge; den här konstruktionen har ingen reverseringsventil, så risken är låg.

## Köldbärar- och vattenflöden

Vid 8 kW behöver köldbärarsidan cirka 1,9 m³/h (31 L/min) vid ΔT 3 K och värmevattnet cirka 1,4 m³/h (23 L/min) vid ΔT 5 K.

| Krets | Effekt | ΔT | Massflöde | Volymflöde |
| --- | --- | --- | --- | --- |
| Köldbärare, 28 % etanol, vid 8 kW värme (B2/W35 värsta fallet) | 6,4 kW | 3 K | 0,51 kg/s | 1,9 m³/h, 31 L/min |
| Köldbärare vid 2,3 kW värme (20 rps) | 1,8 kW | 3 K | 0,14 kg/s | 0,5 m³/h |
| Värmevatten vid 8 kW | 8 kW | 5 K | 0,38 kg/s | 1,4 m³/h, 23 L/min |
| Varmvattenladdning vid 7,7 kW | 7,7 kW | 5–8 K | 0,23–0,37 kg/s | 0,8–1,3 m³/h |

Formel: flöde = effekt / (cp × ΔT), med cp 4,21 kJ/kg·K för etanolblandningen och 4,18 för vatten.

- Kör båda pumparna i proportion till kompressorns varvtal så att ΔT håller sig nära 3 K och 5 K. Vid 20 rps betyder det cirka 25 % flöde; kontrollera att plattvärmeväxlaren fortfarande har turbulent flöde där (valverktyget visar det).
- Din befintliga köldbärarpump och slinga från den gamla värmepumpen är utgångspunkten. Mät borrhålsslingans tryckfall vid 1,9 m³/h innan du köper en köldbärarpump; med förvärmaren utomhus i serie (nedan), lägg till dess tryckfall också.
- Etanol vid −3 °C är cirka fem gånger så trögflytande som vatten vid 35 °C, så tryckfallet på köldbärarsidan är det större av de två.

## Köldbärarförvärmare utomhus (uttjänt utedel)

Den gamla värmepumpens köldbärardata visar att borrhålets gräns är hur snabbt värme tas ut under en kall vecka, inte hur mycket som tas ut över säsongen. Utedelen kan inte hjälpa den veckan, eftersom luften är kallare än köldbäraren. Den kan ändå stå för ungefär 15–45 % av årets värmeuttag ur berget, vilket höjer köldbärartemperaturen och COP på våren och hösten.

**Vad det betyder för den nya pumpen.** Huset behöver samma värme vilken pump som än gör den, så berget får ungefär samma medeluttag. Högre COP tar något mer ur berget per kWh värme (cirka 5 %). Räkna med köldbärare in kring −3,5 till −4 °C och köldbärare ut kring −7 till −8 °C en kall vecka. Det är under golvet på −3 °C köldbärare in i ditt tillägg. APB42 når fortfarande 8 kW där: 79 rps vid B−5/W35 (COP 3,7) och 86 rps vid B−5/W45 (COP 2,7). Arbetsområdet är därför köldbärare in ner till −5 °C och köldbärare ut ner till −8 °C. Etanol på 28 % klarar till cirka −15 °C.

**Vad utedelen kan tillföra.** Med ett års dygnsvärden och ett UA-värde för batteriet på 300–600 W/K (en gissning, se nedan), med batteriet på bara när luften är minst 3 K varmare än köldbärare ut, skulle det ge 3–8 MWh per år. Det är 17–44 % av den värme den gamla värmepumpen tog ur berget, om man antar att den gamla värmepumpens förångare tog cirka 5 kW (modellen är inte antecknad, så detta är en gissning). Dagar kallare än −4 °C ger det under 1 %. De veckorna är det som hjälper lägre framledningstemperatur, elpatronen för de kallaste topparna, eller att acceptera köldbärare in på −4 till −5 °C.

| Lufttemperatur | Köldbärare in i batteriet | Uppskattat tillskott (UA 300–600 W/K, en gissning) |
| --- | --- | --- |
| +15 °C (återladdning på sommaren) | +5 °C | 3–6 kW |
| +10 °C | −3 °C | 4–7 kW |
| +5 °C | −3 °C | 2–4 kW |
| 0 °C | −3 °C | 0,5–1,5 kW, påfrysning börjar |
| −5 °C eller kallare | −3 °C | Negativt: förbikoppla |

UA-gissningen utgår från ett typiskt batteri i en utedel på 8–12 kW. Dess köldmedierör är små (cirka 7 mm), och etanolblandning som rinner i dem i en fas överför värme mycket sämre än kokande köldmedium gjorde, så räkna med 40–60 % av batteriets ursprungliga märkeffekt.

Så ansluts den:

1. Sätt batteriet på det **kalla benet**, mellan förångarens köldbärarutlopp och borrhålet. Där är köldbäraren kallast, så där ger luften mest.
2. Montera en motoriserad 3-vägsventil så att batteriet förbikopplas så fort lufttemperaturen är under köldbärarens temperatur + 3 K. Kör fläkten bara när ventilen skickar köldbärare genom batteriet.
3. Mata alla batteriets slingor parallellt från dess ursprungliga fördelare eller ett nytt samlingsrör, så att tryckfallet hålls lågt. Mät det med vatten vid 1,9 m³/h innan etanol fylls på.
4. Lägg till ett smutsfilter före batteriet och en avluftare i dess högsta punkt.
5. Låt det gå på sommaren så fort luften är varmare än köldbäraren. Med värmepumpen avstängd återladdar en liten köldbärarpump genom batteri och borrhål berget.

Att ta hand om innan enheten återanvänds:

- **Det gamla köldmediet måste tömmas av en certifierad tekniker.** De flesta uttjänta utedelar innehåller R410A eller R32, och att släppa ut eller själv tömma f-gaser är olagligt.
- Spola batteriet med lösningsmedel, sedan vatten, för att få bort kompressorolja innan etanol fylls på.
- Ta bort den gamla kompressorn, 4-vägsventilen och expansionsdelarna, eller skär bort dem ur köldbärarens väg. Fläktmotorn kan sitta kvar; om det är en BLDC-fläkt som drivs av det gamla kortet är det enklare att byta den mot en 230 V EC-fläkt med 0–10 V-ingång.
- Batteriets rör var klassade för köldmedietryck, så köldbärarens 1–2,5 bar är inget problem. Räkna med frost och droppvatten kring 0 °C: ge enheten ett underlag med avrinning.

## Rördimensioner och oljeretur

Använd 5/8" sug-, 3/8" hetgas- och 5/16" vätskeledning, och dra båda gasledningarna så att de faller åt det håll gasen går, utan stigande partier. En stigande sugledning, om en inte går att undvika, ska vara 1/2".

Oljereturen i ett stigande rör beror på gasens hastighet. Kontrollen här använder ASHRAE/Jacobs-kriteriet: lägsta hastighet = 0,85 × √(g × D × (ρolja − ρgas) / ρgas), med olja på 900 kg/m³. Rördimensionerna är koppar enligt EN 12735-1 (5/8" × 1.0 mm, 1/2" och 3/8" och 5/16" × 0.8 mm).

### Sugledning (gas vid förångning −6 °C, 5 K överhettning, 8,4 kg/m³)

| Fall | Massflöde | Hastighet 1/2" | Hastighet 5/8" | Hastighet 3/4" | Minimum i stigare | Tryckfall per meter 5/8" |
| --- | --- | --- | --- | --- | --- | --- |
| 15 rps, B0/W55 (lägsta flöde) | 3,8 g/s | 4,6 m/s | 3,0 m/s | 2,0 m/s | 2,9–3,6 m/s | 0,06 kPa, \~0 K |
| 15 rps, B0/W35 | 4,6 g/s | 5,7 m/s | 3,6 m/s | 2,4 m/s | 2,9–3,6 m/s | 0,08 kPa, \~0 K |
| 20 rps, kall köldbärare (förångning −10 °C) | 5,2 g/s | 7,2 m/s | 4,6 m/s | 3,0 m/s | 3,1–3,8 m/s | 0,11 kPa, 0,01 K |
| 8 kW, B0/W35, 66 rps | 21,8 g/s | 26,8 m/s | 17,1 m/s | 11,4 m/s | | 1,3 kPa, 0,10 K |
| Taket 90 rps, B2/W35 | \~33 g/s | | \~25 m/s | | | \~2,6 kPa, 0,19 K |

Vid 15 rps ligger 5/8" precis vid gränsen för stigare, och 3/4" klarar den inte. Därför måste sugledningen luta mot kompressorn. Med cirka 1,2 m 5/8" plus böjar (säg 2 m ekvivalent) kostar sugledningen cirka 0,2 K vid 8 kW och under 0,4 K vid taket på 90 rps. Det är en godtagbar COP-förlust.

### Hetgasledning (gas vid kondensering 37 °C)

| Fall | Hastighet 3/8" | Hastighet 1/2" | Tryckfall per meter 3/8" |
| --- | --- | --- | --- |
| 15 rps, B0/W55 | 2,2 m/s | 1,1 m/s (under stigarens minimum på 1,4 m/s) | 0,2 kPa |
| 8 kW, B0/W35 | 17,5 m/s | 8,9 m/s | 6,7 kPa, \~0,18 K |
| Varmvatten, 83 rps | 9,7 m/s | 4,9 m/s | 3,6 kPa, \~0,05 K |

3/8" för med sig oljan vid alla varvtal och kostar under 0,2 K per meter. Håll den under 1,5 m och låt den falla ner i kondensorns övre inlopp.

### Vätskeledning

5/16" passar Danfoss ETS 6-anslutningarna (7,94 mm). Vid 8 kW är hastigheten cirka 1,5 m/s med ungefär 1,7 kPa/m (0,05 K per meter), och den rymmer cirka 15 g R290 per meter. 3/8" skulle rymma 24 g per meter utan någon nytta. Torkfilter och synglas lägger till 10–20 kPa, fortfarande gott och väl inom marginalen på 3 K underkylning (cirka 110 kPa vid 37 °C).

### Oljefällor och blindledningar att undvika

- Ingen U-böj eller svacka i sugledningen mellan förångare och kompressor; olja samlas där vid lågt varvtal och kommer tillbaka som en plugg när varvtalet stiger.
- Inga rörstumpar, pluggade T-rör eller oanvända mätgrenar på gasledningarna. Sätt serviceuttag (Schrader) direkt på raka rör.
- 3-vägsventilen för varmvatten sitter på vattensidan, så köldmediekretsen har ingen gren och ingen blindledning i något av lägena. Behåll det så.
- Din oljeboost (≥ 55 rps i 2–3 min var 2:a h under 35 rps) passar den här konstruktionen: vid 55 rps har 5/8"-sugledningen cirka 14 m/s, fyra gånger stigarens minimum.

## Inställningar för överhettning, underkylning, EEV och skydd

Kör överhettningen på 5 K och räkna med 2–5 K underkylning vid husvärme; det finns ingen köldmedietank, så underkylningen bestäms av fyllningen och är det värde du fyller efter.

| Inställning | Husvärme | Varmvatten | Varför |
| --- | --- | --- | --- |
| Börvärde överhettning (EEV-regulatorn) | 5 K (4–7) | 4 K (3–5) | SCI kräver bara > 0 K; 5 K ger marginal mot vätskeslag när varvtalet ändras snabbt |
| Överhettning vid < 25 rps | 5 K | | Var 6–8 K till 24 dec 2026. Mer skulle tvinga förångaren kallare; höj den bara om ventilen pendlar |
| Larm för låg överhettning (regulatorn) | < 2 K i 30 s | < 2 K | Regulatorn stänger ventilen och rapporterar |
| Överhettning på hetgasen | ≥ 10 K | ≥ 10 K | Krav från SCI; den överordnade styrningen kontrollerar det |
| Underkylning när fyllningen är klar | 3–5 K vid B0/W35, 30 rps | stiger till 6–10 K | Ingen köldmedietank: högsidan rymmer mer vätska vid högt kondenseringstryck |

### EEV och regulator

> **Ändrat 2026-12-18:** EEV är nu en Sanhua DPF 2.0C med regulatorn Sanhua SEC611-R6 och superkondensatorn SP02. Detaljerna finns i README och elplanen. Texten om ETS 6 / Carel nedan är kvar som referens.

- **Danfoss ETS 6** med 5/16" (7,94 mm) ODF-anslutningar anger R290, MOPD 35 bar, högsta arbetstryck 47 bar ([produktsida ETS 6-25](https://store.danfoss.com/en/Cooling/Valves/Expansion-Valves/Electric-Expansion-Valves/Electric-expansion-valve%2C-ETS-6---25/p/034G5030)). ETS 6-25 är märkt 23 kW på R410A, vilket är för stort: välj ETS 6-14 eller 6-18 efter att ha kontrollerat 1,5–10 kW på R290 i Danfoss Coolselector2.
- **Carel E2V + EVD Evolution** är alternativet och passar naturligt med den separata överhettningsregulatorn i ditt tillägg. EVD Evolution har Modbus så att den överordnade styrningen kan läsa överhettning och ventilläge.
- Sugtryckgivaren måste vara klassad för R290 och av den ratiometriska typ som regulatorn väntar sig. Området är vanligtvis −1 till 9,3 eller 0 till 17 bar: **ta bort den eller stäng av den med ventil under hållfasthetsprovet**.

### Tryck- och temperaturskydd

| Enhet | Inställning | Grund |
| --- | --- | --- |
| Konstruktionstryck PS, högsidan | 30 bar(g) | Kompressorns gräns 31,5 bar(g); mättnad 77 °C |
| HP-pressostat (manuell återställning, säkerhetsklassad) | Bryter vid 27 bar(g) | Mättnad 74 °C, ≤ 0,9 × PS, över legionellapunkten 68 °C (24 bar(g)) |
| HP-gräns i programvaran (överordnad styrning) | Nedrampning från 25 bar(g) | Sparar pressostaten till verkliga fel |
| LP-pressostat | Bryter vid 1,5 bar(g), automatisk återställning | Mättnad −19 °C; köldbärare in på −3 °C ger cirka −9 °C förångning, så den löser bara ut vid ett verkligt fel |
| Låg gräns för köldbärare ut (överordnad styrning) | Stopp vid −10 °C, återstart vid −7 °C | Skyddar borrhålet innan LP-pressostaten agerar |
| Hetgastermostat | **Hårt stopp högst 120 °C** (nedrampning i programvaran vid 110 °C) | SCI:s högsta hetgas 115–120 °C. De 135 °C som stod i grundkraven ligger över kompressorns gräns |
| Starter | ≤ 6/h i programvaran | SCI tillåter 10/h; din regel 15 min på / 10 min av ger högst 2–3/h |

HP-pressostaten, LP-pressostaten och hetgastermostaten måste bryta kompressorn via hårdvara (omriktarens STO-ingång eller huvudkontaktorn), inte via Home Assistant eller PLC:n. Brytare som sitter inne i köldmedielådan måste vara täta typer lämpliga för A3, eftersom deras kontakter kan ge gnistor.

## Uppskattning av fyllningen

Kretsen bör behöva cirka 210–430 g R290 (rättat 24 dec 2026 med de valda delarnas verkliga volymer och det mindre torkfiltret; var 190–390 g). Ventilationen är dimensionerad för högst 400 g. Kompressorn (gas i skalet plus propan löst i oljan) är den största och mest osäkra delen.

| Del | Volym | Medeldensitet (uppskattning) | Fyllning |
| --- | --- | --- | --- |
| Kondensor, köldmediesidan | 0,57 L | 125–185 kg/m³ (gas, tvåfas, lite vätska) | 70–110 g |
| Förångare, köldmediesidan | 0,48 L | 40–95 kg/m³ | 20–45 g |
| Vätskeledning 5/16", 1 m | 0,032 L | 473 kg/m³ | 15 g |
| Torkfilter DML 033s (0,051 L), synglas, EEV-hus | \~0,07 L | 473 kg/m³ | 30–35 g |
| Hetgas 3/8", 1 m | 0,049 L | 30–45 kg/m³ | 2 g |
| Sug 5/8", 1,2 m | 0,18 L | 8,4 kg/m³ | 2 g |
| Gas i kompressorskalet | okänd fri volym | | 30–100 g (gissning) |
| Propan löst i 0,9 L olja | | | 40–120 g (gissning) |
| **Totalt** | | | **\~210–430 g** |

Så fyller du (från ditt tillägg, med siffror):

1. Väg in 300 g vätska i vätskeledningen under vakuum.
2. Kör vid B0/W35, 30 rps, i 20 minuter och lägg sedan till 10–15 g i taget tills underkylningen vid kondensorns utlopp är 3–5 K med stabil överhettning på 5 K.
3. Kör en varmvattenladdning och kontrollera att underkylningen håller sig under cirka 10 K och hetgasen under 110 °C. Om underkylningen stiger mycket högre är fyllningen för stor för varmvattenläget, eftersom vätskan utan köldmedietank inte har någon annanstans att ta vägen.
4. Skriv den slutliga fyllningen på maskinens märkskylt. SCI:s gräns (fyllning ≤ 4 × oljans massa, cirka 3,2 kg) är långt borta.

Varje 100 g propan är cirka 2,6 m³ luft vid undre brännbarhetsgränsen (LFL 0,038 kg/m³), så att hålla fyllningen låg betyder mer än en bråkdel av COP.

## Säkerhetspunkter för A3

Frånluftsfläkten går hela tiden med minst 400 m³/h (ingen gasdetektor sedan 9 dec), och köldbärar- och vattenkretsarnas automatiska avluftare måste flyttas ut i det fria eller in i den ventilerade lådan, eftersom en läckande plattvärmeväxlare trycker ut propan i vattnet.

### Lådans ventilation

- **Kontinuerligt luftflöde ≥ 400 m³/h.** Om 500 g läcker ut på 4 minuter (den utsläppstid IEC 60335-2-40 antar) är det 2,1 g/s. Att späda det under 50 % av LFL (0,019 kg/m³) kräver 0,11 m³/s = 395 m³/h. IEC:s utkast till formel för ventilerade lådor, 30 × fyllning / LFL, ger samma 395 m³/h ([UCL-artikel om luftflöde vid R290-läckor](https://discovery-pp.ucl.ac.uk/10107060/1/GL2018%20ID104%20-%20min%20airflow%20rate%20to%20dilute%20R290%20leaks.pdf)). Kontrollera mot gällande utgåva av IEC 60335-2-40 före bygget.
- **Kontinuerligt luftflöde 50–100 m³/h** håller lådan i undertryck och för bort små läckor.
- **Kanal Ø160 mm** håller 400 m³/h vid cirka 5,5 m/s. Ta frånluften från lådans lägsta punkt, dra den ut i det fria utan svackor, och låt den sluta minst 1 m från fönster, dörrar och luftintag, helst i eller över marknivå och bort från källaröppningar.
- **Bevis på fläktens luftflöde:** montera en tryck- eller flödesvakt på kanalen. Kompressorn får bara starta när luftflödet är bevisat.
- Fläkten måste vara ATEX-klassad för zon 2, gasgrupp IIA, temperaturklass T1 eller bättre (propan antänds vid cirka 470 °C).

### Gasdetektering och avstängning

- Ingen gasdetektor (beslutat 9 dec). En differenstryckvakt, monterad utanför lådan, bevisar luftflödet, och förlorat luftflöde löser ut samma kedja som ett tryck- eller temperaturfel.
- Vid förlorat luftflöde, utlöst HP eller LP eller hetgastermostaten: fäll huvudkontaktorn (kompressor, omriktare, pumpar, förvärmarens fläkt) och spärra till manuell återställning.
- Frånluftsfläkten måste matas från huvudkontaktorns matningssida, så att den fortsätter gå när allt annat är brutet.
- Prova luftflödesutlösningen varje år genom att blockera intaget.

*Bild: Varje enskilt fel stoppar kretsen och håller frånluftsfläkten igång (hårdkopplad säkerhetskedja · 4 utlösningar, 3 åtgärder)*

Kedjan är hårdkopplad: Home Assistant och PLC:n läser bara dess läge och kan inte åsidosätta den. Frånluftsfläktens egen flödesvakt är en av utlösningarna, så en död fläkt stoppar också kompressorn.

### Propan i köldbärar- och vattenkretsarna (lätt att missa)

En lödd plattvärmeväxlare kan spricka invändigt. Då går propan med 13–25 bar in i köldbäraren eller värmevattnet och kommer ut där de kretsarna avluftas.

- Sätt inte automatiska avluftare eller köldbärar-/värmekretsens säkerhetsventiler i bostadsytan eller det öppna teknikrummet. Sätt dem inne i den ventilerade lådan eller dra deras utlopp ut i det fria.
- Sätt en gasavskiljare (luft- och smutsavskiljare med avluftningen inne i lådan) på båda kretsarna nära plattvärmeväxlarna.
- Varmvattentankens slinga är en tredje barriär: tankens dricksvatten skiljs från värmevattnet av slingan, så propan kräver två fel för att nå kranarna. Behåll det så; använd aldrig en växlare direkt från kondensor till dricksvatten.
- Förvärmarbatteriet utomhus sitter också på köldbärarkretsen, så en plattläcka kan släppa ut propan där. Utomhus är det godtagbart, men håll batteriet borta från öppningar in i huset.

### Lödning, provning och el

- Löd bara på en krets som aldrig har innehållit propan, eller som har tömts, vakuumsugits och spolats med kväve. Ha en kalibrerad gasdetektor igång i rummet under lödningen.
- **Gränser för hållfasthetsprovet:** ditt prov på 32–35 bar ligger över kompressorns klassning på 31,5 bar(g). Prova kretsen vid 1,1 × PS = 33 bar(g) utan kompressorn, eller med kompressorn avstängd från kretsen, och med tryckgivare och LP-pressostat borttagna. Gör sedan ett täthetsprov av hela kretsen vid PS (30 bar(g)) med kväve, plus läcksökning av varje fog med helium eller elektroniskt instrument.
- Inga mekaniska kopplingar (flare eller Rotalock) inne i lådan förutom kompressorns anslutningar om de är sådana. EN 378 förutsätter permanenta fogar för A3-system.
- Inne i lådan bara: kompressorns plintar (ATEX-avskilda enligt SCI), täta pressostater, givare, EEV-spole. Coolvert, kontaktorer, reläer, PLC och pumpstyrningar sitter i det separata elskåpet, med täta kabelförskruvningar genom väggen.
- Använd en gnistfri, A3-klassad vakuumpump och tömningsaggregat för allt arbete på kretsen.

## Svenska lagkrav och certifieringskrav

De två hårda reglerna är att den fasta 400 V-anslutningen måste göras av ett registrerat elinstallationsföretag, och att den uttjänta utedelens f-gas måste tömmas av en certifierad tekniker. Resten är min tolkning av reglerna och bör bekräftas med myndigheten som anges i varje rad.

| Område | Vad som gäller | Vad det betyder för bygget | Bekräfta med |
| --- | --- | --- | --- |
| Elinstallation | [Elsäkerhetslag (2016:732)](https://lagen.nu/2016:732): installationsarbete på fast el måste göras av ett registrerat elinstallationsföretag | En elektriker installerar matningen, huvudbrytaren, huvudkontaktorn och dess säkerhetskedja, och kontrollerar skåpet. Inre kablage i en egenbyggd apparat är inte "installation", men måste ändå vara säkert | Elsäkerhetsverket |
| Hantering av köldmedium | EU:s f-gasförordning 2024/573, art. 10, med genomförandeförordning 2024/2215: från 2025 omfattar certifikaten även kolväten (kategori A1 alla fyllningar, A2 under 3 kg) ([AREA:s guide](https://nvkl.nl/wp-content/uploads/2024/10/AREA-F-gas-guide.pdf)) | Om en privatperson som fyller R290 i sin egen maskin behöver certifikat är oklart. Gå antingen A2-kursen själv eller låt en certifierad tekniker göra tryckprov, vakuumsugning och fyllning | Naturvårdsverket, Incert |
| Uttjänt utedel | F-gasförordningen: f-gaser måste tömmas av certifierad personal | Anlita en certifierad tekniker som tömmer den innan du kapar något rör | Naturvårdsverket |
| Förvaring av brandfarlig gas | [MSBFS 2020:1](https://lagen.nu/msbfs/2020:1): lösa behållare över 30 L får inte förvaras eller användas i ett småhus; skyltar och brandsläckare över 60 L gasol för privatpersoner | Förvara R290-flaskan utomhus eller i ett ventilerat uthus, och köp en liten. 500 g i en sluten krets är långt under gränserna som kräver tillstånd enligt LBE (2010:1011) | Räddningstjänsten |
| Tryckbärande utrustning | PED 2014/68/EU omfattar produkter som släpps ut på marknaden; delarna du köper bär sin egen CE-märkning | En maskin byggd för eget bruk "släpps inte ut på marknaden", så ingen CE-märkning. Följ ändå EN 378 för konstruktionstryck, provning och dokumentation | (ingen myndighet; EN 378 som god praxis) |
| Borrhål och värmepump | Miljöprövningsförordningen: installation av bergvärmepump kräver en anmälan till kommunen | Att byta värmepump på ett befintligt borrhål kräver oftast ingen ny anmälan, men att lägga till utedelen och ändra systemet kan göra det; fråga miljöförvaltningen | Din kommun |
| Försäkring | Hemförsäkringens villkor | Berätta för försäkringsbolaget om en egenbyggd propanmaskin; spara provprotokoll och fyllningslogg | Ditt försäkringsbolag |

Säkerhetsstandarderna att bygga efter, även utan lagkrav: EN 378-1/-2 (konstruktion, provning, märkning), IEC 60335-2-40 (gränser för fyllning, ventilerade lådor, läckagedetektering) och EN 60079-10-1 för den ventilerade zonen runt frånluftsutloppet.

## Första stycklistan

Artikelnummer anges bara där tillverkarens sida bekräftade dem; allt som är märkt "välj" kräver ett slutligt val i tillverkarens verktyg eller en offert. Priser är utelämnade utom där en leverantörs sida visade ett, eftersom gissade priser skulle vilseleda.

### Köldmediekrets (inne i den täta lådan)

| Post | Del | Anslutningar / klassning | Källa |
| --- | --- | --- | --- |
| Kompressor | SCI **APB42FAAMT**, 42 cc BLDC-scroll, R290, olja PZ46M 0,9 L | Högst 31,5 bar(g) kondensering; anslutningsstorlekarna finns inte i databladet: fråga Hawco | [Hawco](https://www.hawco.co.uk/refrigeration/service-components/compressors/42cc-r290-3-phase-inverter-scroll-compressor-10-sc-apb42faamt), £476 exkl. moms (€400 EU-kampanj) |
| Kondensor | Danfoss Micro Plate **H62L-CZ** eller asymmetrisk SWEP-modell för R290 (välj: 0,75–0,9 m², ≤ 0,4 L på köldmediesidan) | Lödning, PS ≥ 30 bar(g) | Återförsäljare för Danfoss/SWEP (Kruff, Frigopartners, Refrico: fråga) |
| Förångare | Danfoss Micro Plate **H39L-EZU** eller asymmetrisk SWEP (välj: 0,8–1,0 m², fördelarinsats) | Lödning, PS ≥ 30 bar(g) | Som ovan |
| Expansionsventil | Sanhua **DPF 2.0C** (10130392402), spole PQ-M10012-004002 (ändrat 2026-12-18; var Danfoss ETS 6-14) | 1/4" (6,35 mm) lödning, MOP 49 bar | Sanhuas EU-återförsäljare |
| …eller | Carel E2V (välj storlek) | ODF | Carels återförsäljare |
| Torkfilter | Danfoss DML 033s, 3/8" ODF, fast kärna, R290-godkänt | Lödning | Kylgrossist |
| Synglas med fuktindikator | 5/16" ODF (bekräfta R290-godkännande) | Lödning | Kylgrossist |
| HP-pressostat | Tät, manuell återställning, säkerhetsklassad; bryter vid 27 bar(g) | Lödd eller kapilläranslutning; ingen flare inne i lådan om det går att undvika | Kylgrossist |
| LP-pressostat | Tät, automatisk återställning; bryter vid 1,5 bar(g) | Som ovan | Kylgrossist |
| Hetgastermostat | Klämmonterad, bryter vid ≤ 120 °C, inom 150 mm från kompressorns utlopp | | Kylgrossist |
| Sugtryckgivare | Ratiometrisk 0,5–4,5 V, område −1 till 9,3 bar(g) eller liknande, R290-klassad, anpassad till EEV-regulatorn | 1/4"-anslutning | Med EEV-regulatorn |
| Temperaturgivare | NTC- eller Pt1000-klämgivare: sug, hetgas, vätska | | Med EEV-regulatorn |
| Serviceuttag | Schraderventiler, lödda, med tätande lock | | Kylgrossist |
| Kopparrör | EN 12735-1: 5/8" × 1.0, 3/8" × 0.8, 5/16" × 0.8 mm | | Kylgrossist |
| Lödning | Silverlod (t.ex. 15 % Ag för Cu–Cu, 40–45 % Ag med flussmedel för mässing/stål), utrustning för kvävespolning | | Kylgrossist |
| Köldmedium | R290 av kylkvalitet, liten flaska | Förvaras utomhus | Kylgrossist |

### Omriktare, styrning och elskåp (separat, tätt mot köldmediet)

| Post | Del | Anmärkning |
| --- | --- | --- |
| Kompressoromriktare | Invertek **Optidrive Coolvert**, 400 V, 5,5 kW, 14 A ut, frame 2 (märkkod 0140) | Bekräfta motordata för APB42 med Invertek; STO SIL3 kopplad till säkerhetskedjan |
| EEV-regulator | Sanhua **SEC611-R6** + superkondensator SP02 (ändrat 2026-12-18; var Carel EVD Evolution) | Överhettning i hårdvara, Modbus till den överordnade styrningen |
| Överordnad styrning | PLC eller ESP32-kort med Modbus RTU | Värmekurva, gradminuter, varvtalsbegäran, ventiler, loggning till Home Assistant |
| Huvudkontaktor och säkerhetsrelä | 3-polig kontaktor plus säkerhetsrelä som kedjar gaslarm, HP, hetgastermostat, bevisat luftflöde | Installeras av en behörig elektriker |
| Huvudbrytare, dvärgbrytare, jordfelsbrytare | Enligt elektrikerns konstruktion | |

### Säkerhet och ventilation

| Post | Del | Anmärkning |
| --- | --- | --- |
| Gasdetektor | Kolvätedetektor med reläutgångar och felutgång (t.ex. Danfoss GDHC-klass; välj) | I lådans lägsta punkt, 10–20 % LFL |
| Frånluftsfläkt | ATEX-kanalfläkt, zon 2, IIA T1 eller bättre, ≥ 400 m³/h vid kanalens tryckfall, Ø160 | Två hastigheter eller EC med tvingad 100 %-ingång |
| Bevis på luftflöde | Differenstryckvakt på kanalen | Startlov för kompressorn |
| Inloppsspjäll | Backspjäll vid lådans nedre intag | |
| Gasavskiljare | Luft-/smutsavskiljare på köldbärare och värmevatten, avluftning inne i lådan | Se avsnittet om A3 |

### Hydronik och förvärmare utomhus

| Post | Del | Anmärkning |
| --- | --- | --- |
| Värmebärarpump | Grundfos UPM3 eller Wilo Para, PWM | 1,4 m³/h vid systemets tryckhöjd |
| Köldbärarpump | PWM-pump, dimensionerad efter mätning av borrhålsslingan plus förvärmaren vid 1,9 m³/h | Klassad för etanol |
| 3-vägsventil för varmvatten | Motoriserad växelventil, DN20–25, med ändlägesbrytare | Växla bara vid lågt kompressorvarvtal |
| Förvärmarens ventil | Motoriserad 3-vägsventil på köldbärarens kalla ben | Förbikoppla under köldbärare + 3 K |
| Förvärmarens fläkt | 230 V EC-fläkt med 0–10 V-ingång om originalfläkten behöver sitt gamla kort | |
| Expansionskärl, säkerhetsventiler, smutsfilter, avstängningsventiler | Köldbärar- och värmekrets | Säkerhetsventilernas utlopp dragna till en säker plats |

## Kostnadsuppskattning (9 dec 2026)

En grov vägledning, i kr inklusive moms. De flesta tillverkare publicerar inga priser, så utom för kompressorn, skenorna, klamrarna och stativet är detta uppskattningar av typiska EU-priser, inte offerter. Siffrorna innehåller redan besparingarna som bestämdes 9 dec: en begagnad tank, billiga skåp, återanvänd eller enklare hydronik och en begagnad fläkt.

| Grupp | kr | Största posterna |
| --- | --- | --- |
| Köldmediekrets | 30 000–48 000 | kompressor ≈ 7 000–8 500 (Hawco £476 + moms + frakt), omriktare 8 000–12 000, 2 plattvärmeväxlare 4 000–8 000, EEV, EVD-regulator och tryckgivare 6 500–10 000, torkfilter, synglas, vibrationsdämpare, pressostater, koppar och silverlod 4 000–7 000, R290 1 000–2 000 |
| Passiv säkerhet | 3 500–7 500 | begagnad ATEX-fläkt 2 000–5 000, tryckvakt 300–600, Ø160-kanaler 1 000–2 000 |
| Hydronik | 6 000–12 000 | återanvänd den gamla värmepumpens pumpar, ventiler och kärl där det går; motoriserade 3-vägs kulventiler; automatiska avluftare; välj köldbärarpump efter dess kurva |
| Varmvattentank | 1 000–4 000 | begagnad |
| Kraft- och styrskåp | 3 000–6 000 | plastlådor IP65, NORVI ESP32, enkla DIN-delar |
| Ramar och låda | 6 000–12 000 | cirka 28 m montageskena, beslag, plåt, packning, klammer |
| Utedel | 1 000–3 000 | uttjänt enhet gratis; stativ 629 |
| **Totalt** | **≈ 55 000–100 000** | inklusive cirka 10 % för frakt, reservdelar och misstag |

Om du också behöver köpa kylverktyg för A3, lägg till 8 000–20 000 kr: vakuumpump, manometrar, våg, kväve och regulator, lödutrustning, läcksökare.

## Öppna frågor och nästa steg

- [ ] Köldbärarens dimensionerande golv satt till −5 °C in / −8 °C ut (beslutat 9 dec 2026).
- [ ] Märke och modell på den uttjänta utedelen, för att uppskatta batteriets verkliga kapacitet som värmesamlare för köldbäraren.
- [ ] Legionella: beslutat 9 dec. Det finns ingen veckocykel; kompressorn stoppar vid 57 °C i tanken (24 dec 2026, var 60 °C), med en enstaka uppvärmning till 65 °C med elpatronen efter lång frånvaro.
- [ ] Ändra hetgastermostaten från 135 °C till ≤ 120 °C.
- [ ] Bekräfta med Invertek att Coolvert har motordata för APB42FAAMT, och fråga Hawco om APB42:s anslutningsstorlekar och vevhusvärmarens data.
- [ ] Kör Danfoss Hexact / SWEP SSP med effekterna i värmeväxlartabellen, och Coolselector2 för storleken på ETS 6.
- [ ] Golvvärme 30/35 eller radiatorer 40/45: vilket har huset? Det ändrar COP med cirka 1,3 enheter.
- [ ] Fråga Naturvårdsverket eller Incert om du behöver A2-certifikatet för att fylla R290 i din egen maskin.

## Rörlayout

Köldmediekretsen stannar inne i den täta lådan och har inga grenar. Växlingen för varmvatten och utedel sker på vatten- och köldbärarsidan, så inget av lägena lämnar en blindledning med köldmedium.

*Bild: Tre kretsar möts bara i de två plattvärmeväxlarna (rörschema · köldmedium, köldbärare med utedel, värme och varmvatten)*

I varje plattvärmeväxlare går de två medierna i motström. Kondensor: köldmediet går in upptill, vattnet går in nertill. Förångare: köldmediet går in nertill, köldbäraren går in upptill.

### Fysisk placering inne i lådan

1. Kompressorn på sina gummifötter på lådans golv.
2. Förångaren monterad bredvid kompressorn med sitt köldmedieutlopp högre än kompressorns suganslutning. Sugledningen faller då hela vägen till kompressorn utan U-böj.
3. Kondensorn på andra sidan, med köldmedieinloppet upptill. Hetgasledningen stiger cirka 0,5 m för att nå den. Den stigaren är godtagbar i 3/8": vid 15 rps är hastigheten 2,2 m/s mot minimum 1,2 m/s.
4. Vätskeledningen faller från kondensorns botten till torkfiltret, synglaset och EEV, och stiger sedan in i förångarens nedre inlopp. Ett tvåfasflöde uppåt är normalt där.
5. Vibrationsdämpare (flätade, lödda ändar) i sug och hetgas, riktade som tillverkaren anger (oftast parallellt med kompressoraxeln) och på en rak sträcka. Använd ingen rörslinga mot vibrationer, eftersom en slinga kan samla olja.

### Tryckfallsbudget vid 8 kW, B0/W35

| Del | Utrymme | Motsvarar i mättnadstemperatur |
| --- | --- | --- |
| Sugledning 5/8", \~2 m ekvivalent | 2,6 kPa | 0,2 K |
| Förångare, köldmediesidan (mål vid val) | | ≤ 0,5 K |
| **Sugsidan totalt** | | **≤ 0,7 K, cirka 2 % COP** |
| Hetgasledning 3/8", \~1,5 m ekvivalent | 10 kPa | 0,27 K |
| Kondensor, köldmediesidan (mål vid val) | | ≤ 0,3 K |
| **Hetgassidan totalt** | | **≤ 0,6 K, cirka 1 % COP** |
| Vätskeledning 5/16" + torkfilter + synglas | \~25 kPa | tar 0,7 K av de 3 K underkylning; ingen COP-kostnad så länge underkylningen ligger över det |

Tumregel: varje 1 K som förloras på sugsidan kostar cirka 3 % COP, och varje 1 K på hetgassidan cirka 2 %.

### Givare och serviceuttag på köldmediekretsen

| Plats | Enhet |
| --- | --- |
| Hetgas, inom 150 mm från kompressorn | Hetgastermostat (≤ 120 °C), hetgasgivare, HP-pressostat, Schraderuttag |
| Sug, 200–300 mm före kompressorn | Sugtryckgivare och sugtemperaturgivare (EEV-regulatorn), LP-pressostat, Schraderuttag |
| Vätskeledning efter kondensorn | Vätsketemperaturgivare (för underkylning), Schraderuttag för fyllning |

Montera tryckgivare och pressostater på rörets ovansida så att olja och vätska inte samlas i deras anslutningar. Varje uttag får ett tätande lock med O-ring.

### Detaljer för köldbärare och värmevatten

- **Gasavskiljare** (luft- och smutsavskiljare) på båda kretsarna nära plattvärmeväxlarna, avluftning inne i lådan (se avsnittet om A3).
- **Säkerhetsventiler**: köldbärare 3 bar, värme 2,5–3 bar. Dra utloppen till ett avlopp inne i lådan eller utomhus, aldrig till det öppna rummet.
- **Expansionskärl**: dimensionera efter kretsarnas volymer (inte kända än). En typisk borrhålsslinga på 150–200 m behöver ett köldbärarkärl på 8–12 L; kontrollera med slingans verkliga volym.
- **Ledningar till utedelen**: 28 × 1.0 Cu eller PEM 32 (cirka 1 m/s vid 1,9 m³/h), helt isolerade med cellgummi mot kondens. Avstängningsventiler och avtappning på båda ledningarna så att batteriet kan tas ur drift. Avluftare i batteriets högsta punkt.
- **3-vägsventiler** (varmvatten och utedel) sitter inomhus i teknikrummet, utanför lådan. Varmvattenventilen växlar först när kompressorn har rampat ner till ≤ 30 rps och dess ändlägesbrytare har bekräftat det nya läget, som i ditt tillägg.
- **Smutsfilter** före båda plattvärmeväxlarna (0,5 mm maskvidd), eftersom lödda plattor lätt sätter igen.

## Servicevänlighet och modularitet

> **Delvis inaktuellt (26 dec 2026).** Den aktuella modullistan, med sex moduler, finns i [README](../README.md#moduler), och numren nedan följer den. Sedan avsnittet skrevs: kompressorn och köldmediekretsen räknas som en modul (1), eftersom de är hoplödda, delar propanfyllningen och sitter i samma låda; de två elektronikdelarna (4a, 4b) delar ett skåp på vänster vägg; modul 3 är en ackumulatortank på 500–700 L med radiatorvatten, inte en slingtank, med radiatorshunten, radiatorpumpen och poolventilen bredvid; EEV-regulatorn är en Sanhua SEC611-R6; läckagesensorn är en Winsen ZRT510E-R290 inne i lådan; och ventilationen (ejektorfläkt, kanaler, spjäll) är modul 6. Elen finns i [electrical-wiring-plan.md](electrical-wiring-plan.md).

Maskinen byggs som moduler: propankrets med kompressor (1, i delarna 1a kompressor och 1b köldmediekrets), hydronik (2), varmvattentank (3), elektronik (4, i delarna 4a kraft och 4b styrning) och utedelen (5). Ventilationen är modul 6 och kom senare. Var och en kan servas eller bytas utan att röra de andra. Layouten hålls kompakt (en kärna på 850 mm; tank och skåp får stå någon meter bort) medan varje lödfog behåller 100 mm utrymme för händer, verktyg och brännare. Bara köldmediesidan förblir lödd, eftersom A3-reglerna utesluter löstagbara kopplingar där; kompressormodulen ansluts till kretsen med bara två lödfogar.

| Modul | Vad som ingår | Hur den tas isär | Öppnar köldmediekretsen? |
| --- | --- | --- | --- |
| 1a. Kompressor | Kompressor på egen basplatta med gummifötter, båda vibrationsdämparna, HP-pressostat, hetgastermostat | Två lödfogar vid dämparnas ändar; motorkabeln lossas i skåp 4a, brytarna i skåp 4b | Ja, två fogar för att byta kompressorn |
| 1b. Köldmediekrets | Kondensor, förångare, EEV-hus, torkfilter, synglas, LP-givare, på en ram i den täta lådan tillsammans med modul 1a | Hydronikens slangar skruvas loss vid unionskopplingar; givarkablarna går obrutna till skåp 4b; ramen lyfts ut | Bara för att byta en lödd del |
| 2. Hydronik | Köldbärar- och värmebärarpump, 3-vägsventiler, avskiljare, smutsfilter, expansionskärl, säkerhetsventiler | Avstängningsventiler och unionskopplingar på varje del | Nej |
| 3. Varmvattentank | Slingtank, elpatron, tankgivare | Unionskopplingar på fyra rör, en kabel till skåp 4a | Nej |
| 4a. Kraftelektronik | Huvudbrytare, säkringar, huvudkontaktor K1, omriktaren Coolvert, EMC-filter, i eget skåp | Delar på DIN-skena, numrerade plintar | Nej |
| 4b. Styrelektronik | PLC eller ESP32, EVD Evolution, säkerhetsrelä, 24 V-aggregat, i eget skåp | Numrerade stickplintar på varje fältkabel | Nej |
| 5. Utedel | Batteri, fläkt, dess 3-vägsventil inomhus | Avstängningsventiler, avtappning och unionskopplingar på båda ledningarna | Nej |

### Modulernas gränssnitt

Varje anslutning mellan modulerna finns listad här, så varje modul kan byggas, provas och bytas enbart efter den här listan. Regler som gäller alla: rör sammanfogas med unionskopplingar eller lödfogar på en märkt plats; kablar slutar på numrerade stickplintar i skåp 4a eller 4b, aldrig med en kontakt inne i köldmedielådan; varje kabel in i lådan går genom en gastät förskruvning (IP66, M20 eller M25). Dimensionerna för vatten och köldbärare kommer från flödena ovan (cirka 23 L/min värmevatten och 30 L/min köldbärare vid 8 kW).

#### 1a. Kompressor

| Gränssnitt | Ansluts till | Typ och koppling | Klassning eller signal |
| --- | --- | --- | --- |
| Hetgasledning | Modul 1b, kondensor | 3/8" Cu, lödfog vid dämparens ände | PS 30 bar(g), upp till 120 °C |
| Sugledning | Modul 1b, förångare | 5/8" Cu, lödfog vid dämparens ände | PS 30 bar(g) (provas som högsida) |
| Motor | Modul 4a, Coolverts utgång | Skärmad 4-ledarkabel, förskruvning in i lådan, kompressorns kopplingslåda | 3-fas variabel frekvens, 15–120 rps |
| HP-pressostat | Modul 4b, säkerhetsrelä | 2-ledare, brytande kontakt | Öppnar vid 27 bar(g), manuell återställning |
| Hetgastermostat | Modul 4b, säkerhetsrelä | 2-ledare, brytande kontakt | Öppnar vid ≤ 120 °C |
| Hetgastemperatur | Modul 4b, PLC | 2-ledare NTC | Nedrampning från 110 °C |
| Montering | Lådans golv | Basplatta på gummifötter, 4 bultar | Bär kompressorns vikt och vridmoment |

#### 1b. Köldmediekrets

| Gränssnitt | Ansluts till | Typ och koppling | Klassning eller signal |
| --- | --- | --- | --- |
| Hetgas- och sugledning | Modul 1a | Som ovan, två lödfogar | PS 30 bar(g) |
| Kondensorns vatten in och ut | Modul 2, värmekrets | G1-gänga på växlaren, unionskoppling och flätad slang | PN10, upp till 60 °C |
| Förångarens köldbärare in och ut | Modul 2, köldbärarkrets | G1-gänga på växlaren, unionskoppling och flätad slang | PN6, ner till −10 °C |
| EEV-spole | Modul 4b, EVD Evolution | 4-ledarkabel till bipolär stegmotor, obruten till skåpet | Regulatorns utgång, 24 V |
| Sugtryck | Modul 4b, EVD Evolution | 3-ledare, ratiometrisk 0,5–4,5 V-givare på ett uttag med ventilinsats | Område till minst 17 bar |
| Sugtemperatur | Modul 4b, EVD Evolution | 2-ledare NTC, klämmonterad | Ingång för överhettning |
| Vätsketemperatur | Modul 4b, PLC | 2-ledare NTC, klämmonterad | Avläsning av underkylning |
| LP-pressostat | Modul 4b, PLC och omriktarens startlov | 2-ledare, brytande kontakt | 1,5 bar(g), automatisk återställning |
| Gasdetektor | Modul 4b, säkerhetsrelä och PLC | 4-ledare: 24 V-matning, reläkontakt, Modbus A/B | Larm vid 15 % LFL, fel = larm |
| Frånluftskanal | Utomhus, ATEX-fläkt | Ø160-kanal från lådans golv | ≥ 400 m³/h vid larm |
| Bevis på luftflöde | Modul 4b, säkerhetsrelä | 2-ledare, differenstryckvakt | Startlov för kompressorn |

#### 2. Hydronik

| Gränssnitt | Ansluts till | Typ och koppling | Klassning eller signal |
| --- | --- | --- | --- |
| Köldbärare från och till borrhålet | Borrhålets kollektor | DN25–32 (PEM 32 eller 28 Cu), avstängningsventil och unionskoppling | PN6, etanol 28–30 % |
| Köldbärare till och från utedelen | Modul 5 | 28 Cu eller PEM 32, unionskoppling vid 3-vägsventilen | PN6 |
| Köldbärare till och från förångaren | Modul 1b | Flätad slang, G1 unionskoppling | PN6 |
| Värmevatten till och från kondensorn | Modul 1b | Flätad slang, G1 unionskoppling | PN10 |
| Värme fram och retur | Husets värmesystem | DN25 (28 Cu), avstängningsventil och unionskoppling | PN10, 30/35 eller 40/45 °C |
| Tankslingans fram och retur | Modul 3 | DN25, unionskoppling | PN10, upp till 65 °C |
| Pumpmatning × 2 | Modul 4a | 3-ledare 230 V | Enligt pumpens märkskylt |
| Pumpvarvtal × 2 | Modul 4b, PLC | 2-ledare PWM (plus återkoppling om pumpen har det) | Följer kompressorns varvtal |
| 3-vägsventiler × 2 (varmvatten, utedel) | Modul 4a kraft, modul 4b signal | 24 V eller 230 V matning, 0–10 V eller 3-punkts, ändlägesbrytare | Växla bara vid ≤ 30 rps |
| Köldbärar- och vattentemperaturer | Modul 4b, PLC | 2-ledare NTC eller Pt1000 i dykfickor | Köldbärare in/ut, vatten in/ut |
| Säkerhetsventilernas utlopp | Avlopp, draget enligt avsnittet om A3 | Gängat utlopp | Köldbärare 3 bar, värme 2,5–3 bar |

#### 3. Varmvattentank

| Gränssnitt | Ansluts till | Typ och koppling | Klassning eller signal |
| --- | --- | --- | --- |
| Slingans fram och retur | Modul 2, varmvattenventil | Tankslingans gänga, unionskoppling | PN10, upp till 65 °C |
| Kallvatten in | Vattenledningsnätet, med tankens säkerhetsgrupp | Tankens gänga, unionskoppling | Nätets tryck, tankens egen säkerhetsventil |
| Varmvatten ut | Kranar | Tankens gänga, unionskoppling | Upp till 65 °C |
| Elpatron | Modul 4a, egen kontaktor och säkring | 230 V- eller 400 V-kabel till elpatronen, inbyggt överhettningsskydd | Ofta 3 kW, steg till 65 °C varje vecka |
| Tanktemperatur | Modul 4b, PLC | 2-ledare NTC i tankens dykficka | Stopp vid 57 °C |

#### 4a. Kraftelektronik

| Gränssnitt | Ansluts till | Typ och koppling | Klassning eller signal |
| --- | --- | --- | --- |
| Nätmatning in | Husets elcentral | 5-ledare 400 V (L1–L3, N, PE) till huvudbrytaren | Säkringsstorleken bestäms av din elektriker från totallasten |
| Kompressormotor | Modul 1a | Skärmad 4-ledare från Coolvert, jordad i båda ändar | Variabel frekvens |
| Elpatron | Modul 3 | Via egen kontaktor och säkring | Enligt elpatronens märkning |
| Matning till pumpar, ventiler, fläkt | Modul 2 och 5 | 230 V-utgångar på säkrade plintar | Enligt märkskylt |
| Frånluftsfläkt | Utomhus, ATEX-fläkt | Alltid spänningssatt matning, inte via K1 | Går 100 % vid larm |
| Matning till skåp 4b | Modul 4b | 230 V till 24 V-aggregatet | Liten, separat säkrad |
| K1:s spole och omriktarens STO | Modul 4b, säkerhetsrelä | 24 V DC styrledningar | Öppnar vid varje säkerhetsutlösning |
| Omriktarens varvtal och status | Modul 4b, PLC | RS485 Modbus RTU (eller 0–10 V och relä) | Varvtalsbegäran, ström, fel |

#### 4b. Styrelektronik

| Gränssnitt | Ansluts till | Typ och koppling | Klassning eller signal |
| --- | --- | --- | --- |
| Ingångar för givare och brytare | Modul 1a, 1b, 2, 3, 5 | Numrerade stickplintar | Som i modultabellerna ovan |
| Säkerhetsutgångar | Modul 4a | K1:s spole, omriktarens STO, tvingad fläkt | 24 V DC |
| Modbus RS485-buss | Coolvert, EVD Evolution, gasdetektor | Tvinnat par, avslutat i båda ändar | Modbus RTU |
| Pumparnas PWM och ventilsignaler | Modul 2 | 2-ledare var | PWM, 0–10 V |
| Varvtal på utedelens fläkt | Modul 5 | 2-ledare | 0–10 V |
| Home Assistant | Husets nätverk | Ethernet eller Wi-Fi | MQTT eller Modbus TCP, bara avläsning och börvärden |

#### 5. Utedel

| Gränssnitt | Ansluts till | Typ och koppling | Klassning eller signal |
| --- | --- | --- | --- |
| Köldbärare in och ut | Modul 2, utedelens ventil | 28 Cu eller PEM 32, isolerat, unionskopplingar och avstängningsventiler | PN6, etanol 28–30 % |
| Avtappning | Mark eller avlopp | Ventil i lägsta punkten | För tömning före service |
| Fläktens matning | Modul 4a | Kabel till enhetens befintliga fläktmotor | Enligt fläktens märkskylt (enhetens modell är fortfarande okänd) |
| Fläktens varvtal | Modul 4b, PLC | 2-ledare | 0–10 V, om fläkten tar emot det |
| Lufttemperatur | Modul 4b, PLC | 2-ledare NTC | Batteriet på när luft ≥ köldbärare ut + 3 K |
| Montering | Markstativ eller väggfäste | Enhetens egna fötter | Bort från frånluftsutloppet |

### Modulerna, ritade

*Bild: Modul 1a och 1b: kompressor och köldmediekrets delar den täta lådan (köldmedieram i den täta lådan)*

Kompressorn (modul 1a) sitter på sin egen basplatta och ansluts till köldmediekretsen (modul 1b) i två lödfogar, så den kan bytas utan att störa plattorna. Bara slangar, unionskopplingar och kablar korsar lådans väggar. Placeringarna är schematiska; den verkliga layouten håller 100 mm fritt runt varje fog.

*Bild: Modul 2: pumpar, ventiler och kärl, var och en utbytbar för sig (köldbärar- och värmekrets)*

Båda kretsarna följer samma ordning: expansionskärl på pumpens sugsida, smutsfilter före plattvärmeväxlaren, luftavskiljare där mediet är varmast. Streckade rutor sitter i andra moduler.

*Bild: Modul 3: varmvattentanken står för sig själv, ansluten med fyra unionskopplingar och en kabel (varmvattentank)*

Tanken är en egen modul: värmepumpen laddar den genom slingan till 57 °C, och elpatronen är en reserv (inget steg till 65 °C varje vecka sedan 9 dec).

*Bild: Modul 4a och 4b: kraft- och styrelektronik i två separata skåp (elskåp, tre DIN-skenor)*

Kraftelektroniken (modul 4a) och styrelektroniken (modul 4b) är separata skåp, så nät- och motorkablar delar aldrig utrymme med signalkablar, och vart och ett av skåpen kan bytas för sig. Säkerhetsreläet i skåp 4b bryter huvudkontaktorn och omriktarens STO i skåp 4a vad PLC:n än gör.

*Bild: Modul 5: utedelen värmer den kallaste köldbäraren när luften tillåter (utedel och dess förbikopplingsventil)*

Batteriet sitter på det kalla benet efter förångaren. När luften är för kall skickar ventilen köldbäraren rakt förbi, och batteriet kan stängas av och tömmas för service utan att röra resten.

### Illustrationer med mått

Det här är illustrationer, inte CAD-ritningar. Modulernas yttermått är mina förslag, dimensionerade för serviceåtkomst; de enda delmått som hittills tagits från datablad är kondensorn H62L (524 × 117 mm, cirka 48 mm djup med 30 plattor) och kompressorns vikt (30,3 kg).

*Bild: Kärnan på 850 mm; tank och skåp kan stå 1–2 m bort (illustration · alla moduler längs en vägg, mått i mm)*

Kompakt layout (9 dec): hydronikmodulen sitter ovanpå lådan i stället för på en egen väggskiva, lådan krymper till 850 × 650 × 900 mm, och de två skåpen smalnas av till 500 mm och staplas bredvid. Som ritat blir det cirka 2,3 m vägg i stället för 3,1 m, men bara kärnan har fast storlek; resten kan flyttas. Varje modul går fortfarande att ta loss för sig; hydronikens ram skruvas i lådans tak och lyfts av när dess ventiler stängts. Genomföringar för slangar och kablar i lådans tak måste vara gastäta.

*Bild: Modul 1a och 1b i en kompakt låda på 850 × 650 × 900 mm (illustration · inne i lådan, modul 1a och 1b)*

Den smalare lådan behåller 100 mm mellan kompressor, förångare och kondensor, och 100 mm ovanför kondensorns övre fogar. Att gå mindre än så skulle innebära att ge upp de 100 mm lödutrymme, vilket jag inte skulle göra. Frånluftsöppningen sitter vid golvet, eftersom propan är tyngre än luft.

### Vad som måste sitta nära, och vad som kan flyttas

| Delar | Avstånd | Varför |
| --- | --- | --- |
| Kompressor, kondensor, förångare, torkfilter, EEV (modul 1a och 1b) | Inne i en låda; vätskeledning ≤ 0,5 m | Köldmediefyllningen (cirka 15 g per meter vätskeledning) och A3-gränsen för fyllningen |
| Gasdetektor, frånluftsöppning | Inne i lådan, vid golvet | Propan samlas lågt |
| Hydronik (modul 2) och plattvärmeväxlarna | Direkt på lådan, slangar under 1 m | Korta slangar håller tryckfall och köldbärarvolym nere |
| Styrskåp (6) och lådan | Inom 1–2 m | Stegmotor- och givarkablar går obrutna; håll dem korta och borta från motorkablar |
| Kraftskåp (5) och kompressorn | Inom 1–2 m | Skärmad motorkabel från omriktaren; kortare är bättre för EMC (kontrollera Inverteks gräns) |
| Varmvattentank (4) | 1–2 m går bra | Rör- och tankförluster stannar inomhus och värmer huset på vintern; isolera rören ändå, för sommaren och för att behålla tankens laddning |
| Utedel (7) | Var den får plats utomhus | Bara köldbärarrör; håll den borta från frånluftsutloppet |

Den fasta kärnan är alltså lådan på 850 × 650 mm med hydroniken ovanpå. Tanken och båda skåpen kan placeras där rummet passar, någon meter eller två bort.

### Anslutningar mellan lådan och hydroniken

Fyra rör korsar lådans tak: köldbärare in, köldbärare ut, värmevatten in och värmevatten ut. Alla fyra använder samma kedja av delar, så en uppsättning reservdelar passar alla. Inga kablar går mellan modul 1b och 2: temperaturgivarna på hydroniksidan går direkt till skåp 4b.

*Bild: Varje rör mellan låda och hydronik använder samma kedja (anslutningsdetalj · en rörkedja och takgenomföringarna)*

**Kedjan, från växlaren och utåt**

1. **Växlarens anslutning.** H62L-CX i Danfoss butik har G1 utvändig gänga på vattensidan. Bekräfta gängan på exakt den variant du beställer; vissa större modeller har G1¼ och behöver då en förminskning.
2. **Böjlig slang.** Korrugerad rostfri slang med fläta, DN25, svivelmuttrar och plana EPDM-packningar i båda ändar. 0,5 m för de övre anslutningarna och 1,0 m för de nedre. Slangen tar upp vibrationer och gör att en växlare kan lyftas ut utan att något kapas.
3. **Takgenomföring.** En G1 skottkoppling genom ett Ø34 mm hål, tätad med en O-ring mot taket och klämd med en låsmutter. Det håller lådan gastät, så att frånluftsfläkten kan hålla undertryck.
4. **T-rör för avtappning/påfyllning.** En ½″ kulventil med slangnippel och lock, strax ovanför taket. Den tömmer det korta benet ner till växlaren, cirka 0,5 L per meter slang.
5. **T-rör för givare.** En ½″ dykficka för temperaturgivaren på in-/utloppet, utanför lådan så att en givare kan bytas utan att öppna något.
6. **Kulventil för avstängning.** DN25 med fullt genomlopp och unionskoppling. När de fyra ventilerna stängts och de fyra avtappningarna öppnats är köldmediemodulen fri från hydroniken.

**Dimensioner och tryckfall (min uppskattning)**

| Krets | Flöde | Hastighet i DN25 | Tryckfall per anslutning (slang + kopplingar) | Båda anslutningarna |
| --- | --- | --- | --- | --- |
| Köldbärare, 28 % etanol, −5 °C | 30 L/min | 1,0 m/s | cirka 5 kPa | cirka 11 kPa (1,1 m tryckhöjd) |
| Värmevatten, 35–45 °C | 23 L/min | 0,8 m/s | cirka 3 kPa | cirka 5 kPa (0,5 m tryckhöjd) |

Uppskattningen räknar med 1 m korrugerad slang vid tre gånger friktionen i ett slätt rör plus sex hastighetshöjder för kopplingarna. Båda siffrorna är små jämfört med plattvärmeväxlarna och borrhålet, så DN25 är rätt. DN20 skulle ge köldbäraren 1,6 m/s och ungefär dubbla tryckfallet.

**Punkter om A3 och kondens**

- Om en växlare läcker invändigt följer propan med köldbäraren eller vattnet upp i modul 2. Dra luftavskiljarnas avluftningar tillbaka in i lådan genom två ½″ skottkopplingar ("avluftningsreturer" på takplanen), och montera inga automatiska avluftare någon annanstans i modul 2.
- Köldbärarsidan går ner till −8 °C. Isolera köldbärarslangarna och kopplingarna inne i lådan med diffusionstätt cellgummi på 19 mm, limmat i ändarna, annars bildas is och droppvatten ovanför kompressorn.
- Använd plana packningar på alla unionskopplingar, inget lin. Gängade kopplingar på köldbärarsidan behöver ett tätningsmedel som tål etanol.

**Delar till alla fyra anslutningarna**

| Post | Antal | Specifikation | Anslutning | Klassning |
| --- | --- | --- | --- | --- |
| Böjlig slang | 4 (2 × 0,5 m, 2 × 1,0 m) | Korrugerad rostfri, flätad, DN25 | G1 invändig svivel i båda ändar, EPDM-packningar | PN10, −30 till +110 °C |
| Skottkoppling | 4 | Mässing eller rostfritt, O-ringstätning mot ytan, låsmutter | G1 utvändig på båda sidor, Ø34 mm hål | PN10 |
| Skottkoppling för avluftningsretur | 2 | Samma typ | G½ | PN10 |
| T-rör och ventil för avtappning/påfyllning | 4 | T-rör med ½″ gren, ½″ kulventil, slangnippel, lock | G1 / G½ | PN10 |
| T-rör och dykficka för givare | 4 | T-rör med ½″ gren, dykficka för 6 mm-givare | G1 / G½ | PN10 |
| Kulventil för avstängning | 4 | Fullt genomlopp DN25, med unionskoppling, spakhandtag | G1 | PN10 eller högre |
| Isolering | cirka 4 m | Cellgummi, 19 mm på köldbärare, 13 mm på värme | — | −40 till +105 °C |
| Reservpackningar | 1 sats | G1 plana EPDM | — | — |

Allt detta är vanliga VVS-delar; jämför på Prisjakt.

**Provning**

Provtryck varje krets med vatten vid 1,5 × säkerhetsventilens inställning (4,5 bar) i 30 minuter före isolering. Kör sedan frånluftsfläkten och prova med rök runt varje skottkoppling för att kontrollera att taket är tätt.

### Regler som gör den servicevänlig

- **Delar som slits eller går sönder sitter utanför kretsen:** EEV-spolen (dras av ventilhuset), alla temperaturgivare (klämmonterade), tryckgivaren (på en anslutning av Schradertyp med ventilinsats, så att den kan bytas med bara en puff gas), pumpar (pumphuvudet byts på avstängda pumphus), ställdon (tas loss från ventilhusen), fläktar, omriktaren och styrenheterna. Nästan varje troligt fel åtgärdas utan att tömma köldmediet.
- **Delar som kräver att kretsen öppnas:** kompressor, plattvärmeväxlare, EEV-hus, torkfilter. Med en fyllning på cirka 300 g är det snabbare och säkrare att tömma allt än att stänga av sektioner. Jag rekommenderar inga kulventiler för köldmedium; var och en tillför en spindeltätning som kan läcka.
- **Utrymme runt varje lödfog:** minst 100 mm fritt på alla sidor, så att en fog kan kapas och lödas om med värmeskydd och kvävespolning utan att grannarna tas bort. Placera torkfiltret så att ett nytt kan lödas in efter varje gång kretsen öppnats.
- **Böjliga hydronikanslutningar:** flätade slangar med unionskopplingar mellan modul 1b och 2. Köldmediemodulen kan då skruvas loss och flyttas utan att tömma systemet, efter att fyra ventiler stängts.
- **Åtkomst:** lådan har en avtagbar frontpanel med packning. Frånluftsfläkten fortsätter gå medan panelen är av.
- **Märkning:** varje rör, ventil, kabel och plint märkt enligt schemana. För en servicelogg med fyllning, tryckprov och bytta delar.

### Vad det extra utrymmet kostar

Nästan inget på sug och hetgas (under 3 g per extra meter). Vätskeledningen är den dyra, med cirka 15 g per meter 5/16", så håll kondensor, torkfilter, EEV och förångare nära varandra och sprid ut resten. En extra 0,5 m vätskeledning ger cirka 8 g; uppskattningen är 210–430 g mot ett tak på 400 g, så undvik det om du kan.

## El-, styr- och säkerhetsschema

Alla delar som kan ge gnistor sitter i det täta elskåpet; inne i köldmedielådan finns bara kompressorns plintar, täta brytare, givare och EEV-spolen. Varje säkerhetsutlösning öppnar huvudkontaktorn och omriktarens STO genom en hårdkopplad, spärrad seriekedja, så ingen programvara kan hålla kompressorn igång.

*Bild: Säkerhetsutlösningar verkar via hårdvara; PLC:n sätter bara varvtal och börvärden (blockschema för el och styrning · skåp och köldmedielåda)*

Frånluftsfläkten är inte ritad: den hänger på den alltid spänningssatta matningen, och säkerhetsreläet tvingar den till 100 % (se avstängningskedjan i avsnittet om A3).

### I/O-lista

| Signal | Från → till | Typ | Anmärkning |
| --- | --- | --- | --- |
| HP-pressostat | Lådan → säkerhetsrelä | Brytande potentialfri kontakt | Bryter vid 27 bar(g), manuell återställning |
| Hetgastermostat | Lådan → säkerhetsrelä | Brytande potentialfri kontakt | ≤ 120 °C |
| Gasdetektorns larm och fel | Lådan → säkerhetsrelä | Brytande reläkontakter | 10–20 % LFL; fel = larm |
| Bevis på frånluftsflöde | Kanal → säkerhetsrelä | Differenstryckvakt, brytande/slutande | Startlov för kompressorn |
| LP-pressostat | Lådan → PLC och omriktarens startlov | Brytande potentialfri kontakt | 1,5 bar(g), automatisk återställning; ingen säkerhetsutlösning |
| Säkerhetsrelä → K1:s spole, omriktarens STO, tvingad fläkt | Skåpet | 24 V DC / 230 V | STO kopplas enligt Coolvert-manualen |
| Begärt kompressorvarvtal | PLC → Coolvert | Modbus RTU (eller 0–10 V) | 15–90 rps värme, 65–80 rps varmvatten |
| Omriktarens status, ström, fel | Coolvert → PLC | Modbus RTU | |
| Överhettning, ventilläge, sugets tryck/temperatur | EVD → PLC | Modbus RTU | Regulatorn sköter överhettningen själv |
| Temperatur på hetgas, vätska, köldbärare in/ut, vatten in/ut | Givare → PLC | NTC / Pt1000 | Hetgas används för nedrampningen vid 110 °C |
| Köldbärarpump, värmebärarpump | PLC → pumpar | PWM | I proportion till varvtalet |
| 3-vägsventil för varmvatten, 3-vägsventil för utedel | PLC → ställdon | 230 V 3-punkts eller 0–10 V, med ändlägesbrytare | Växla bara vid ≤ 30 rps |
| Utetemperatur, förvärmarens fläkt | PLC | NTC in, 0–10 V ut | Batteriet på när luft > köldbärare ut + 3 K |
| Tanktemperatur | Givare → PLC | NTC | Stopp vid 57 °C, sakta ner från 50 °C; ingen uppvärmning till 65 °C varje vecka |
| Status till Home Assistant | PLC → HA | MQTT eller Modbus TCP | Bara avläsning och börvärden; ingen säkerhetsfunktion |

### Kopplingsregler för A3

- Kabelförskruvningar genom lådans vägg måste vara gastäta (IP66 eller bättre); täta oanvända hål.
- Inga kontakter, plintar eller reläer inne i lådan. Givarkablarna går obrutna in i skåpet.
- Kompressorns kopplingslåda måste vara stängd med SCI:s ATEX-avskilda plintlock monterat. Jorda kompressorn, båda plattvärmeväxlarna och lådan.
- Coolverts motorkabel är skärmad och jordad i båda ändar, dragen åtskild från givarkablar. Montera omriktarens EMC-filter och en nätdrossel om Inverteks manual kräver en vid din matning.

## Tillägg till stycklistan och klassningar

De här delarna kompletterar den första stycklistan ovan. Varje del på köldmediesidan måste vara klassad för PS ≥ 30 bar(g) på högsidan och godkänd för R290 (A3). Poster märkta (ändrad) följer de fyra ändringarna av grundkraven som godkändes 9 dec 2026.

### Köldmediesidan, tillagda delar

| Post | Specifikation | Anslutning | Klassning | Källa |
| --- | --- | --- | --- | --- |
| Vibrationsdämpare × 2 | Flätad rostfri, kopparändar, 5/8" sug och 3/8" hetgas | ODF-lödning | ≥ 30 bar(g), R290-godkänd | Kylgrossist (Kruff, Frigopartners, Refrico: fråga) |
| Vätsketemperaturgivare | Kläm-NTC/Pt1000 som passar PLC:ns ingång | Klämma | | Med EEV-regulatorn |
| Hetgastemperaturgivare | Kläm-NTC, område till 150 °C | Klämma | | Med EEV-regulatorn |
| Hetgastermostat (ändrad) | Bryter vid ≤ 120 °C, manuell återställning, tät | Klämmonterad | | Kylgrossist |
| Kondensor och förångare (ändrade) | Asymmetriska R290-växlare med liten volym (Danfoss H62L-CZ / H39L-EZU eller motsvarande SWEP) i stället för B8T/B12 | ODF-lödning | PS ≥ 30 bar(g) | Återförsäljare för Danfoss/SWEP |
| Köldmedieskylt och logg | Märkning enligt EN 378: köldmedium, fyllning, PS, provdatum | | | Egentillverkad |

### Hydronik- och köldbärarsidan

| Post | Specifikation | Anslutning | Klassning | Källa |
| --- | --- | --- | --- | --- |
| Gas-/luftavskiljare × 2 | Mikrobubbelavskiljare, DN20–25, avluftning dragen in i lådan | Gängad eller press | PN6 eller högre | VVS-webbutik |
| Smutsfilter × 2 | 0,5 mm maskvidd, före varje plattvärmeväxlare | Gängad | PN10 | VVS-webbutik |
| Säkerhetsventiler | Köldbärare 3 bar, värme 2,5–3 bar, utlopp draget till avlopp | Gängad | | VVS-webbutik |
| Expansionskärl | Köldbärare 8–12 L (kontrollera slingans volym), värme dimensionerat efter systemets volym | Gängad | | VVS-webbutik |
| Rör till utedelen | 28 × 1.0 Cu eller PEM 32, cellgummiisolering | Press / klämring | | VVS-webbutik |
| Avstängningsventiler och avtappningar | På båda sidor om varje plattvärmeväxlare och utedelen | Gängad | PN10 | VVS-webbutik |
| Elpatron (ändrad) | För legionellasteget på 65 °C varje vecka, storlek efter tankens muff (ofta 3 kW) | Tankens muff | | VVS-webbutik |
| Temperaturgivare | Köldbärare in/ut, vatten in/ut, tank, uteluft | Dykficka eller klämma | | VVS-webbutik / PLC-leverantör |

### Verktyg för bygge, provning och fyllning

| Post | Specifikation |
| --- | --- |
| Kvävgasflaska (syrefri) och regulator | Regulator till ≥ 40 bar ut, plus en spolregulator med lågt flöde för lödning |
| Provmanometrar | Kalibrerade, område ≥ 40 bar för hållfasthetsprovet (ändrat: kompressor, tryckgivare och LP-pressostat avskilda) |
| Vakuumpump | A3-klassad, gnistfri, med vakuummeter i mikron (mål < 250 mikron, stigningsprov 10 min) |
| Fyllningsvåg | 1 g upplösning |
| Läcksökare för kolväten | Elektronisk, känslig för propan, plus en personlig gasvarnare vid lödning |
| Tömningsaggregat | A3-klassat, om du någon gång ska öppna kretsen igen |

Priserna är fortfarande öppna: be Hawco, Kruff, Frigopartners och Refrico om offerter på kyldelarna, och jämför hydronikdelar på Prisjakt mellan VVS-webbutiker, mot de här tabellerna. Bara priset på APB42 (£476 exkl. moms, €400 EU-kampanj hos Hawco) är bekräftat.

### Var man köper (kontrollerat 9 dec 2026)

| Del | Var | Sett pris | Anmärkning |
| --- | --- | --- | --- |
| Kompressor SCI APB42FAAMT | [Hawco](https://www.hawco.co.uk/refrigeration/oem-components/compressors/sci-vertical-scroll-compressors) (UK, skickar till EU) | £476 exkl. moms, €400 EU-kampanj | R290 enligt databladet. Fråga Hawco vilken omriktare och vilka inställningar SCI godkänner. Reserv: Allegro (Igloo\_Store, PL), 3 475 zł med ljudhuv; köp bara om säljaren skriftligen bekräftar att den är ny och skickas till Sverige. |
| Kompressoromriktare | [asb-drives](https://www.asb-drives.eu/equipment/freq/id/coolvert/) (DE), [inverterdrive.com](https://inverterdrive.com/group/AC-Inverter-Drives-400V/Invertek-ODV-3-240058-3F12-MN) (UK) | Coolvert: visas inte. Optidrive Eco 2,2 kW: £398 exkl. moms, cirka 7 veckor | Den minsta 400 V Coolvert som listas är 5,5 kW / 14 A; överdimensionerad men fungerar. Eco är inte Coolvert: använd den bara om Invertek bekräftar att den kan köra APB42. |
| EEV Danfoss ETS 6-14, 034G5015 | [Danfoss butik](https://store.danfoss.com/en/p/034G5015); köp via en Danfoss-grossist (Kruff, Frigopartners) | Inte offentligt | R290-godkänd, MOPD 35 bar, högst 47 bar, 5/16" ODF. Spolen är en separat del. |
| EEV-regulator Carel EVD Evolution | [Kältefischer](https://shop.kaeltefischer.ch/en/catalogue/carel-superheat-controller-evd-evolution-with-tlan-and-plan-124023?va=115705) (CH); ny och begagnad på eBay.de | Inte offentligt | Välj en version med RS485/Modbus och bekräfta koden med säljaren. |
| Plattvärmeväxlare Danfoss H62L | [Danfoss butik, H62L-CX 30 plattor](https://store.danfoss.com/en/p/021H0162) | Inte offentligt | 48 bar, R290-godkänd, G1-gänga på vattensidan, 3/8" och 5/8" lödning på köldmediesidan. Antalet plattor bekräftas i Danfoss dimensioneringsverktyg. |
| Plattvärmeväxlare SWEP B8THx30 (reserv) | [Schiessl](https://schiessl-kaelte.com/en_DE/Shop/Evaporators-condensers/Plate-heat-exchangers/Soldered/SWEP-plate-heat-exchanger-45bar-B8THx30-1P-SC-M-4x3-4-amp-16solder~p25770) (DE), Frigopartners | Pris efter inloggning; i lager | 45 bar. R290 anges inte på sidan. |
| Gasdetektor Danfoss DST G290, 073G2062 | [Danfoss butik Sverige](https://store.danfoss.com/se/en/p/073G2062) | Inte offentligt | Relä och Modbus, 24 V, larm vid 15 % LFL. Passar avstängningskedjan som den är ritad. |
| Andra gassensor (tillval) | [DigiKey: Amphenol SGX INIR7-R290](https://www.digikey.ie/en/products/detail/amphenol-sgx-sensortech/INIR7-R290-CAN/26410210) | €59,65 exkl. moms, 10 i lager | En ren sensor, inte en certifierad detektor. Bara som extra avläsning till PLC:n. |
| ATEX-frånluftsfläkt | [Systemair EX](https://systemair.com/en-ie/products/fans/centrifugal-fans/ex) eller [MAICO DZR Ex](https://maico-ventilatoren.com/en/products/g/dzr-ex-e-dn-200-g67200) via deras återförsäljare | Inte offentligt | Zon 2 (II 3G) eller bättre, minst 400 m³/h vid kanalens tryckfall. |
| R290 | Svenska kylgrossister (Kylma, Refrico) | Inte kontrollerat | R290 av kylkvalitet i en påfyllningsbar flaska, aldrig campinggasol. |

Utanför EU säljer Sanhua och andra kinesiska tillverkare EEV och plattvärmeväxlare på Alibaba och AliExpress till låga priser. De har sällan PED-/CE-papper eller en angiven R290-klassning, så använd dem bara på vatten- och köldbärarsidan, aldrig i propankretsen.

Inte prissatt än: pressostater, torkfilter, synglas och vibrationsdämpare. Danfoss och Castel gör R290-godkända versioner som säljs av samma grossister.

## Källor

- [Datablad SCI APB42FAAMT](https://www.hawco.co.uk/product/attachment/APB42FAAMT/42CC_R290_3-Phase_Inverter_Scroll_Compressor_SCI_APB42FAAMT_Datasheet_2024.pdf) och [datablad APB33FAAMT](https://www.hawco.co.uk/product/attachment/APB33FAAMT/33CC_R290_3-Phase_Inverter_Scroll_Compressor_SCI_APB33FAAMT_Datasheet_2024.pdf) (Hawco)
- [Hawcos sortiment av SCI-scrollkompressorer](https://www.hawco.co.uk/refrigeration/oem-components/compressors/sci-vertical-scroll-compressors)
- [Invertek Optidrive Coolvert, specifikation](https://www.invertekdrives.com/coolvert/specification)
- [Produktsida Danfoss ETS 6-25](https://store.danfoss.com/en/Cooling/Valves/Expansion-Valves/Electric-Expansion-Valves/Electric-expansion-valve%2C-ETS-6---25/p/034G5030)
- [Danfoss lödda plattvärmeväxlare för R290](https://www.danfoss.com/en-gb/about-danfoss/news/dcs/optimized-and-ultra-safe-brazed-plate-heat-exchangers-for-r290-from-danfoss-lower-refrigerant-charge-and-higher-heat-transfer/)
- [Datablad SWEP B12](https://www.swepgroup.com/content/dam/swep/product-datasheets/SWEP-B12-en.pdf)
- [UCL: lägsta luftflöde för att späda R290-läckor](https://discovery-pp.ucl.ac.uk/10107060/1/GL2018%20ID104%20-%20min%20airflow%20rate%20to%20dilute%20R290%20leaks.pdf)
- [AREA:s guide till f-gasförordningen 2024/573](https://nvkl.nl/wp-content/uploads/2024/10/AREA-F-gas-guide.pdf)
- [MSBFS 2020:1](https://lagen.nu/msbfs/2020:1), [Elsäkerhetslag 2016:732](https://lagen.nu/2016:732)
- Egenskaper för köldmedium och köldbärare: CoolProp 8.1 (Propane, INCOMP::MEA 28 %)
