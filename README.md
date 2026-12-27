# Egenbyggd bergvärmepump, 8 kW med R290

En egenbyggd inverterstyrd bergvärmepump på cirka 8 kW (köldbärare/vatten) för ett hus i Sverige: propan (R290), 400 V 3-fas, metriska delar, byggd i sex moduler som var för sig går att serva eller byta.

**Läge i december 2026:** konstruktion, beräkningar, elplan och ett första styrprogram. Inget är köpt eller byggt. Alla siffror är beräknade, inte uppmätta. Styrprogrammet är **inte provat på riktig hårdvara**.

Projektet delas för att få synpunkter. Kritik och förslag är välkomna, gärna som issue. En sammanfattning på fem sidor finns som [PDF](projektbeskrivning.pdf).

> **Varning.** R290 är propan, ett brännbart köldmedium (klass A3). Det här är ett privat egenbygge och ingen färdig eller godkänd konstruktion. Den som bygger något liknande gör det på eget ansvar och måste själv ta reda på vilka regler, certifikat och behörigheter som gäller.

![Hela anläggningen i 3D-modellen med de sex modulerna numrerade](images/plant-overview-sv.png)

*Layout 26 dec 2026, med frontpaneler borttagna och väggar bortskurna. Tanken, shuntgruppen och fläkten är platshållare.*

## Innehåll

| Fil | Innehåll |
|---|---|
| [`docs/BOM.md`](docs/BOM.md) | **Stycklista**: artikelnummer, anslutningar, tryckklasser, antal, priser och köplänkar per modul |
| [`docs/build-instructions.md`](docs/build-instructions.md) | **Bygg- och monteringsanvisning** steg för steg: lödning med skyddsgas, tryckprov, vakuum, propanfyllning, första start |
| [`docs/design-sizing.md`](docs/design-sizing.md) | Dimensioneringen: driftpunkter, kompressorval, COP, värmeväxlare, flöden, rör och oljeretur, överhettning/underkylning, fyllning, A3-säkerhet, gränssnitt mellan modulerna |
| [`docs/calculation-check.md`](docs/calculation-check.md) | Oberoende kontroll av beräkningarna: vad som håller och vad som rättades |
| [`docs/electrical-wiring-plan.md`](docs/electrical-wiring-plan.md) | Elplan: matning och grupper, säkerhetskedja, Modbus, I/O-lista, kabellista |
| [`docs/wiring/`](docs/wiring/README.md) | Kopplingsscheman, fyra blad (SVG och [PDF](docs/wiring/wiring-diagrams.pdf)) |
| [`docs/control-software.md`](docs/control-software.md) | Varför styrprogrammet bygger på ESPHome |
| [`docs/control-program.md`](docs/control-program.md) | Styrprogrammet i [`firmware/`](firmware): vad det gör, inställningar, tester, vad som ska kontrolleras på bänken |
| [`docs/frikyla.md`](docs/frikyla.md) | Frikyla från borrhålet på sommaren (tillval) |
| [`docs/chinese-refrigerant-parts.md`](docs/chinese-refrigerant-parts.md) | Kinesiska/asiatiska alternativ till ventil, plattvärmeväxlare och kompressor |
| [`firmware/`](firmware) | ESPHome-konfiguration och regelkod i C++ med tester mot en simulerad värmepump. **Inte provad på hårdvara** |
| [`scripts/`](scripts) | Beräkningsskript (CoolProp) och skripten som ritar kopplingsschemana |

Dimensioneringen skrevs först och en del har ändrats sedan dess. Där den skiljer sig från listan nedan gäller listan nedan.

## Vad som gäller nu

**Köldmediekrets**
- R290, beräknat 210–430 g, absolut tak 400 g (det ventilationen är dimensionerad för), ingen vätskebehållare, fylls på våg i vätskefas.
- Kompressor: ME-SCI **APB42FAAMT**, BLDC-scroll 42 cc, 15–120 rps, olja PZ46M 0,9 L. Cirka 8 kW vid 66 rps på B0/W35 (COP cirka 4,5) och 79 rps på B−5/W35.
- Frekvensomriktare: Invertek **Optidrive Coolvert**, 400 V 3-fas (CV-2-4-0140-3-F-H-E, frame 2), varvtal via Modbus.
- Kondensor: Danfoss **H62L-CZ, 30 plattor, 111B8363** (godkänd för R290, 0,57 L på köldmediesidan).
- Förångare: Danfoss **H39L-EZU, 36 plattor, 111B8655**.
- Expansionsventil: Sanhua **DPF 2.0C** med spole PQ-M10012-004002, styrd av överhettningsregulatorn Sanhua **SEC611-R6** (Modbus) med superkondensatormodulen **SP02**, så att ventilen stänger vid strömavbrott. Ingen magnetventil.
- Vätskeledning: kondensor → torkfilter DML 033s → synglas med fuktindikator → EEV → förångare. Rör 5/8" sug, 3/8" hetgas, 5/16"–3/8" vätska, mjuka böjar, inga oljefickor.
- Hårdlödd krets, inga kulventiler på köldmediesidan, 100 mm fritt runt varje fog, kort vätskeledning.
- Tillval som inte rekommenderas: sug-/vätskeväxlare (IHX). Hetgasen når då 128–136 °C vid W55 och varmvatten, över gränsen 120 °C.

**Temperaturer och styrning**
- Köldbärare 28–30 viktprocent etanol, dimensionerad för 0 °C in / −3 °C ut, lägst −5 in / −8 ut; stopp vid köldbärare ut −10, omstart vid −7. ΔT 3 K.
- Värme ΔT 5 K.
- **Ackumulatortank** 500–700 L radiatorvatten med tappvattenväxlare inuti. En laddventil skickar värmepumpens vatten till tankens topp för varmvatten (65–80 rps upp till cirka 50 °C, sedan ner till 25–30 rps och stopp vid 57 °C) eller till tankens mitt vid radiator- eller pooltemperatur. Radiatorerna och poolen hämtar värme från tankens mitt via en shunt (max 55 °C). Termostatisk blandningsventil på varmvattnet ut. Ingen veckovis legionellakörning; en enstaka höjning till 65 °C efter lång frånvaro.
- **Elpatron** 3 × 2 kW, lågt monterad, är reserv och lager för solöverskott (tanken kan då gå till cirka 75 °C).
- **Pool:** en poolventil efter radiatorshunten skickar radiatorvatten till den befintliga poolväxlaren (max 38 °C), i sista hand efter varmvatten och husvärme. En flödesvakt bekräftar att poolpumpen går.
- **Frikyla (tillval):** på sommaren kyler borrhålet en fläktkonvektor, cirka 2 kW, med kompressorn avstängd. Se [frikyla](docs/frikyla.md).
- Hetgas: varvtalet sänks vid 110 °C, stopp vid 120 °C.
- Oljeboost: efter drift under 35 rps, kör 55–75 rps i 2–3 min ungefär var 1–2 h. Kortaste gångtid 15 min, kortaste stopptid 10 min.
- Överhettningen sköts av SEC611. En ESP32 på DIN-skena (NORVI IIOT AE01-R) med ESPHome sköter värmekurva, gradminuter, kompressorvarvtal, ventiler, fläkt och larm, och syns i Home Assistant men går på egen hand utan den.

**Borrhål och utedel**: borrhålet har för lite effekt under kalla veckor (köldbärare in mot −3,5 till −4 °C efter en vecka med nästan oavbruten drift), men berget återhämtar sig varje sommar. Utedelen från en gammal luftvärmepump förvärmer därför köldbäraren när det är milt ute, främst höst och vår. Då sparas borrhålets värme till de kalla veckorna, när den behövs bäst. Den sitter på det kalla benet, med en förbikopplingsventil (används när luften är minst 3 K varmare än köldbäraren); under de kalla veckorna är den förbikopplad. Den hjälper också när poolen värms upp i början av säsongen, då det behövs mycket värme.

## Moduler

| # | Modul | Vad som ingår |
|---|---|---|
| 1 | Propankrets med kompressor | Allt som innehåller propan, i en tät låda cirka 850 × 560 × 900 mm (0,43 m³) med fyra avtagbara paneler. Kompressorn har egen bottenplatta och bara två lödfogar |
| 2 | Hydronik | I en låda ovanpå, 850 × 360 × 720 mm: köldbärarpump (återanvänd), värmebärarpump Grundfos **ALPHA2 GO 25-75 180** (PWM), laddventil Tonhe 24 V DC motorkulventil DN25, förbikopplingsventil för utedelen ESBE VRG131 + ARA643, luftavskiljare och smutsfilter. Ingen propan |
| 3 | Ackumulatortank och radiatorsida | Tank 500–700 L, elpatron 3 × 2 kW, radiatorshunt, radiatorpump och poolventil |
| 4 | Elskåp | Ett stålskåp cirka 600 brett × 800 högt × 250 djupt mm, delat av en jordad plåtvägg. **400 V-halvan:** huvudbrytare, säkringar, jordfelsbrytare för elpatronen, kontaktorer, omriktaren (kylflänsarna genom bakväggen). **24 V-halvan:** ESP32, relämodul, SEC611 + SP02, nätaggregat. Sitter utanför propanlådan, högre upp |
| 5 | Utedel | Batteri och fläkt från en uttjänt luftvärmepump |
| 6 | Ventilation och läckagesensor | Vanlig fläkt utomhus med munstycke och blandningsrör (ejektor), friskluftskanal med strypfläns och flödesvakt, backspjäll, propansensor lågt i lådan |

Ramarna skruvas, inget svetsas.

## R290-säkerhet (A3, brännbart)

- Tät propanlåda med undertryck. Inga tändkällor inuti: bara täta eller hermetiska brytare och givare. All el sitter i elskåpet utanför. Cirka 16 g propan räcker för att lådans luft ska kunna bli brännbar.
- **Ejektor i stället för ATEX-fläkt:** en vanlig fläkt utomhus blåser ren luft genom ett munstycke som suger lådan tom; fläkten rör aldrig lådans luft. Uteluft in upptill (Ø160), ut vid golvet till det fria, aldrig genom husets ventilation. Flödet (cirka 365 m³/h för 400 g) måste bevisas på den tomma lådan innan någon propan fylls på.
- **Propansensor inne i lådan,** lågt (Winsen ZRT510E-R290, infraröd, gjord för R290-värmepumpar, larm vid 10 % LFL). Läcka, sensorfel eller tappad signal stoppar kompressorn och startar fläkten. Ingen rutinmässig vädring: fläkten står still utom vid ett 1 minuts fläktprov en gång i veckan.
- **Läckagetecken från själva kretsen** startar också fläkten: tryck som faller snabbare än 0,5 bar/s, stilleståndstryck under mättnadstrycket vid lådans temperatur, utlöst LP-pressostat, något fel eller uppstart. En långsam förlust (EEV öppnar, överhettningen upp, underkylningen ner) ger servicelarm. Metoden är inte erkänd i IEC-standarden.
- **Flödesvakt** över en strypfläns i friskluftskanalen bevisar flödet vid fläktprovet och vid varje larm, annars spärr.
- Avtappning, avluftning och säkerhetsventiler på köldbärar- och värmekretsen leds ut i det fria eller in i lådan, eftersom en läcka i en plattväxlare kan föra propan in i vattenkretsarna.
- Provning: hållfasthetsprov 33 bar(g) med kompressor, tryckgivare och LP-pressostat avskilda, täthetsprov 30 bar(g), kvävgas vid lödning, vakuum under 250 µm med A3-klassad pump.

## El i korthet

En matning 3 × 16 A → låsbar arbetsbrytare → tre grupper: kompressor (C16 3-polig, kontaktor K1, Coolvert), elpatron 6 kW (C10 3-polig, jordfelsbrytare typ A 30 mA, tre kontaktorer för 2 kW-steg, används bara när kompressorn står eller går under 60 rps) och 230 V hjälputrustning (personskyddsbrytare C10).

- **Krets A**, hårdkopplad 24 V DC: nödstopp → HP-pressostat (manuell återställning, cirka 27 bar(g)) → LP-pressostat (1,5 bar(g)) → hetgastermostat 120 °C → K1:s spole.
- **Krets B**, startlov: ESP32 "drift" → K1:s hjälpkontakt → relä KR, som sluter omriktarens STO-ingång. ESP32:an ger "drift" bara medan propansensorn är frisk och inte larmar.
- **Krets C**, fläkt: fläkten matas genom en brytande kontakt i KF, så den går vid krasch, bortfall av 24 V eller när krets A har löst ut.
- Modbus RTU: ESP32 → omriktare → SEC611 → energimätare. Propansensorn har en egen RS485-ledning (fast 2400 baud).

Detaljer i [elplanen](docs/electrical-wiring-plan.md) och [kopplingsschemana](docs/wiring/README.md).

## Kostnad

Beräknat cirka **96 000 kr ± 6 000 kr** inklusive moms, utan verktyg och utan ramar och plåt. Uppdelning per grupp i [stycklistan](docs/BOM.md).

## Öppna punkter

- Ejektorns verkliga luftflöde, uppmätt på den tomma lådan.
- Motordata för kompressorn till omriktaren (mot-EMK, Ld, Lq) och högsta provtryck på sugsidan.
- Artikelnummer för täta, R290-godkända HP- och LP-pressostater.
- Utedelens fabrikat och modell (avgör batteriets UA-värde, gissat 300–600 W/K).
- Hur mycket det hjälper de kalla veckorna att avlasta borrhålet på hösten. Loggdata tyder på att uttaget månaderna före en köldknäpp bara ändrar köldbärartemperaturen med under 0,1 °C.
- Vad som gäller för certifikat för propanhantering i en egen anläggning hemma.

## Om materialet

Dokumenten är skrivna med hjälp av AI (Claude) och granskade av ägaren, men inte av någon kylfackman. Läs dem som ett arbetsunderlag, inte som en färdig ritning. 3D-modellen och tillverkarnas CAD-filer finns inte med här; artikelnumren i stycklistan räcker för att hämta dem hos respektive tillverkare.
