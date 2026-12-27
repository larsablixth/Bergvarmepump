# Kopplingsscheman

Fyra ritade blad för inkopplingen av värmepumpen, gjorda från [elplanen](../electrical-wiring-plan.md) som den ser ut 26 dec 2026. Det omfattar ackumulatortanken, Tonhe-ventilerna, Sanhuas EEV-regulator, Winsen-sensorn, skåpet på vänster vägg och frikylan. I mobilen: tryck på ett blad och zooma in. För utskrift, använd [wiring-diagrams.pdf](wiring-diagrams.pdf) (A3 liggande, ett blad per sida).

**Orange streckad text eller etikett** markerar ett plintnummer, en ledarfärg eller en inställning som ingen manual vi har sett bekräftar. Kontrollera det på själva delen innan du kopplar in den.

| Blad | Vad det visar |
| --- | --- |
| [1 · Kraft](sheet-1-power.svg) | Matning, huvudbrytare, de tre grupperna, kompressorns omriktare, elpatronens steg, pumpar, fläkt, nätaggregat |
| [2 · Säkerhetskedja](sheet-2-safety-chain.svg) | 24 V-kretsarna A (K1), B (startlov KR), C (fläktspärr KF), spolarna till elpatronens steg, KR-kontakterna vid omriktaren |
| [3 · Styrning](sheet-3-controller-io.svg) | Alla in- och utgångar på NORVI och relämodulen med 16 kanaler, med kabelnummer för var och en |
| [4 · Fältutrustning](sheet-4-field-devices.svg) | 24 V-säkringar, motorventiler, shunt, bussar, pumparnas PWM, givare, SEC611, plintraden X2 |

![Blad 1](sheet-1-power.svg)
![Blad 2](sheet-2-safety-chain.svg)
![Blad 3](sheet-3-controller-io.svg)
![Blad 4](sheet-4-field-devices.svg)

## Beteckningar på bladen

- **Delar i skåpet:**
 - Q0 huvudbrytare.
 - F1–F3 gruppernas dvärgbrytare, Q2 jordfelsbrytare.
 - F10–F17 de små säkringarna för 24 V / 5 V.
 - K1 kompressorkontaktor, K2a–K2c elpatronens steg.
 - KF fläktkontaktor, KR driftrelä.
 - K3/K4 pumpreläer.
 - U1 omriktare, P1 energimätare.
- **Styrningens delar:**
 - A1 NORVI, A2 relämodul, A3 SEC611, A4 SP02 superkondensator, A7 andra RS485-porten, A8 analoga ingångar ADS1115; B7 radiatorernas gränstermostat.
 - A5 andra RS485-porten, A6 1-wire-master.
 - G1–G4 nätaggregat.
- **Motorer:**
 - M1 kompressor.
 - M2 köldbärarpump, M3 värmebärarpump, M4 radiatorpump, M5 kylpump.
 - M6 ejektorfläkt, M7 kylflänsfläkt.
- **Fältutrustning:**
 - Y1 varmvattenventil, Y2 poolventil, Y3 förbikoppling av utedelen, Y4 radiatorshunt, Y5 EEV-spole.
 - B1 HP-pressostat, B2 LP-pressostat, B3 hetgastermostat.
 - B4 flödesvakt för luft, B5 elpatronens överhettningsskydd, B6 flödesvakt för poolen.
 - BP1/BP2 tryckgivare, GS1 Winsen läckagesensor.
- **Plintrader och kablar:**
 - X1 är plintraden i 400 V-halvan, X2 den i 24 V-halvan.
 - W01–W28 är kabelnumren från elplanens kabellista.

## Kontroll av spänningsfall och signaler (26 dec 2026)

Längderna gäller nuvarande layout: skåpet på vänster vägg, tanken i rummet intill, utedelen cirka 4 m utanför och poolväxlaren vid poolpumpen. Varje längd har cirka 0,3–0,5 m marginal. Mät på plats innan du köper. Kopparn räknas varm (70 °C) för kraftkablarna.

**Kraftkablar: alla räcker som de är valda.**

| Kabel | Last | Längd | Spänningsfall | Bedömning |
| --- | --- | --- | --- | --- |
| W01 matning 5G2.5 | 16 A, 3-fas | från husets elcentral (okänd) | 0,25 V per meter: 15 m 0,9 %, 30 m 1,9 %, 45 m 2,8 % | Räcker upp till cirka 45 m. Längre: ta 5G4. Jordslingan måste också hålla sig under cirka 1,4 Ω, eftersom grupp 1 saknar jordfelsbrytare. 30 m lägger till cirka 0,4 Ω, så mät vid omriktaren. |
| W02 motor 4G1.5 skärmad | cirka 10 A | 4 m | 1,0 V (0,3 %) | Räcker |
| W03 elpatron 5G1.5 värmetålig | 8,7 A per element | 4,3 m | 1,1 V (0,5 %) | Räcker |
| W06 fläkt 3G1.5 gummi | cirka 4 A, 12 A vid start | 8 m | 1,0 V, 2,9 V vid start (1,3 %) | Räcker |
| W04, W05, W26, W28 pumpar 3G1.0 | < 1 A | 3,5–4,3 m | < 0,2 V | Räcker |
| W29 utedelens fläkt 3G1.5 | cirka 0,5 A | 10 m | 0,15 V | Räcker |
| W17, W24 Tonhe-ventiler 4×0.75 | 0,5 A i 5 s | 3,5–4,3 m | 0,1 V | Räcker |
| W18 förbikopplingsventil 4×0.75 utomhus | cirka 0,25 A AC | 10 m | 0,12 V | Räcker |
| Spolar till kontaktorer och reläer, 24 V DC | ≤ 0,12 A var | inne i skåpet | försumbart | Räcker |

**Den enda som behövde ändras: läckagesensorns matning (W23).** Winsen-sensorn vill ha 5,0 ± 0,1 V. Dess värmare mot kondens gör att den drar upp till 0,3 A en stund. På ett par 0,5 mm² över 5 m faller spänningen 0,1 V, alltså hela toleransen. **Ändring:** W23 blir en skärmad kabel med 3 par (Li2YCY (TP) 3×2×0.5). Två par bär +5 V / 0 V parallellt och ett par bär RS485. Det halverar spänningsfallet till 0,05 V. Trimma G3 så att sensorn får 5,05 V med värmaren av, och kontrollera sedan att den ligger mellan 4,95 och 5,10 V medan värmaren går.

**Signalkvalitet:**

- **1-wire-temperaturgivarna: ändrat.** Planen hade en enda buss med en 10 m gren till poolen. På 1-wire ger en lång gren reflektioner, så avläsningar faller bort. Cirka 15 givare på 35–40 m kabel är också mer än vad ett vanligt ESP32-stift med 4,7 kΩ pull-up klarar pålitligt. **Ändring:** en 1-wire-master DS2482-800 (A6, på NORVI:s I2C, aktiv pull-up) med **fyra separata slingor där givarna sitter på rad**:
 - W20a värmepump, 4 m: köldbärare in/ut, värme fram/retur, skåp.
 - W20b tankrum, 5 m: tank topp/mitt/botten, shuntens framledning, paret för frikyla.
 - W20c poolväxlare, cirka 15 m: poolvatten in, växlarens retur.
 - W20d uteluft, cirka 10 m.

 Använd skärmad CAT6 (F/UTP) till varje slinga. Lägg DQ och GND på ett tvinnat par, VDD och GND på ett annat, och jorda skärmen bara vid skåpet. Mata givarna från VDD, inte i parasitläge. Om den valda NORVI-modellen har I2C uttaget återstår att kontrollera. Om inte, använd tre eller fyra lediga GPIO-stift, en slinga var, med 2,2 kΩ pull-up.
- **Modbus (W09):** cirka 2 m vid 9600 baud (8N1; Coolvert P6-02 = 0, P6-03 = 0), vilket är mycket kort. Använd 120 Ω i båda ändar och bias (vilomotstånd) bara i ESP32-änden. Jorda skärmen bara i ESP32-änden. Räcker.
- **Winsens RS485:** 2400 baud över 5 m behöver inget avslutningsmotstånd. Den andra portens bias-motstånd håller ledningen lugn i vila. Planen sa 120 Ω vid sensorn. Det är inte fel, men det behövs inte, så det är struket.
- **Pumparnas PWM (W15, W16):** 100–4000 Hz öppen kollektor över 3,5 m. Använd skärmad LiYCY 3×0.5, skärmen vid skåpet. Räcker. En bruten ledare gör att pumpen går på fullt varv (värmeprofil), vilket är ofarligt.
- **Hetgasens tryckgivare (W13):** 10 mA matningsström över 3,5 m ger ett fel på 2,5 mV, cirka 0,02 bar. Räcker. Det större felet är själva 5 V-matningen (G4, ±1–2 %), eftersom signalen följer den. Kalibrera värdet en gång mot SEC611:s sugtryck vid stillestånd. Det hårda stoppet vid 27 bar sköts ändå av HP-pressostaten.
- **Hetgastemperatur (W14):** ledarna till PT1000 lägger till 0,25 Ω, cirka 0,06 K. Räcker. Med en NTC blir det ännu mindre.
- **Poolens flödesvakt (W25, 15 m):** en 24 V-kontakt med cirka 5 mA från DI-ingången. Den strömmen räcker för att hålla kontakten ren. Använd ett skärmat par och håll det åtskilt från poolpumpens 230 V-kabel.
- **Spänningsspikar från spolar:** varje DC-spole som ett NORVI- eller modulrelä kopplar får ett transientskydd. Det gäller KR, KF, K2a–K2c, K3 och K4 (diod eller varistor som instickmodul; ABB AF09 har en inbyggd). Det skyddar reläkontakterna och håller spikar borta från givarkablarna.
- **Avstånd och skärmar:**
 - Håll W01–W06, W26 och W28 minst 100 mm från alla signalkablar, och korsa dem i rät vinkel.
 - I tankrummet går elpatronens kabel W03 (kopplar 26 A) och pumpkabeln W26 bredvid W17/W24/W27 och 1-wire-slingan W20b. Håll 100 mm där också, eller använd en delad kabelränna.
 - Jorda signalskärmar bara i skåpänden. Kläm motorkabelns skärm 360° i båda ändar.

**Annat som ritningsarbetet visade:**

- **KR behöver fler kontakter:** självhållning, STO, SEC611:s driftingång och en ledig. Finder 40.52 i planen har bara två. Använd en Finder 55.34 (4 växlande, 24 V DC) på sockel 94.04.
- **STO ligger kvar på KR (26 dec 2026):** i Modbus-läge (P1-11 = 0) är STO omriktarens enda hårdkopplade frigivning, och start och varvtal går via Modbus, så STO måste ligga kvar på KR. Omriktarens egen vevhusvärmning (kräver sluten STO) är avstängd, och inget värmeband monteras: SCI:s datablad kräver inget vid den här fyllningen (≤ 4 × oljans massa tillåts, cirka 0,43 kg används), och kompressorn står varmare än förångaren. Efter långa stopp startar ESP32:an mjukt i stället (2 min på lägsta varvtal). DI1 är bara felåterställning i Modbus-läge, så den är inte längre kopplad till KR.
- **Utedelens fläkt (tillagd 26 dec 2026):** den saknade kabel, säkring och utgång. Den går nu på grupp 3 via gränssnittsrelä K5 (modulens kanal 15) och kabel W29 (H07RN-F 3G1.5, 10 m, cirka 0,5 A, försumbart spänningsfall), med en låsbar servicebrytare vid utedelen. Använd utedelens egen fläkt bara om den är en vanlig 230 V AC-motor (behåll dess driftkondensator). Många utedelar med inverter har en DC-fläkt som behöver sitt gamla kretskort; sätt då dit en 230 V EC-fläkt med fast varvtal i stället.
- **K1 behöver tre slutande hjälpkontakter:** krets B, krets C och DI2. Det betyder ett frontblock med 2 NO utöver den inbyggda.
- **Kylflänsfläkten M7 hade ingen utgång.** Den använder nu relämodulens kanal 7.
- **Kort och fördelning av reläer (27 dec 2026, från styrprogrammet):** NORVI IIOT AE01-R. KR, KF och K2a–K2c sitter på dess egna reläer, eftersom ett relä på en I2C-modul behåller sitt läge om ESP32:an dör. Ventiler, shunt, pumpar och fläktar sitter på I2C-relämodulen (kanal 1–8 och 11). Spolen till radiatorpumpens K3 går genom B7, en anliggande gränstermostat på 60 °C (W31), så att en shunt som en död ESP32 lämnat öppen inte kan överhetta radiatorerna eller poolen. Hetgastryck och hetgastemperatur går till en ADS1115 (A8) på 3,3 V; givaren på 0,5–4,5 V går in via en spänningsdelare 10 kΩ / 22 kΩ. Modbus går med 9600 8N1.
- **Ingen rutinmässig vädring (26 dec 2026):** läckagesensorn i lådan ersätter spolningen varje timme och före start, så flödesvakten har lämnat krets B (inget luftflöde att bevisa vid start) och går bara till DI1. Den bevisar fläkten i ett 1 minuts prov varje vecka och vid varje larm. KR är nu STO, SEC611 drift och två lediga.
- **Förregling av radiatorshunten:** kanal 9 ("öppna") är dragen genom den brytande kontakten i kanal 10 ("stäng"), så shuntmotorn kan aldrig få båda samtidigt.

## Så görs bladen

`python3 scripts/wiring_diagrams.py` skriver de fyra SVG-filerna här, med orden från `scripts/wiring_diagrams_sv.py`. Ändra skriptet, inte SVG-filerna, så att bladen följer planen. `--lang en` skriver de engelska originalen till `docs/wiring/en/`. `node scripts/wiring_pdf.js <mapp>` skriver en mapps blad till dess PDF.
