"""Swedish words for scripts/wiring_diagrams.py --lang sv.

One line per text in the drawings: English => Swedish. Texts that are only codes
(W09, X2:20, DI1 ...) need no line. When a text in wiring_diagrams.py changes,
change its line here too; the script names every text that has no Swedish line.
Keep the Swedish about as long as the English, the boxes do not grow.
"""
import re

WORDS = '''
House board: fuse 3×16 A gG / C => Husets elcentral: säkring 3×16 A gG / C
(not behind a shared type A RCD) => (ej bakom gemensam jordfelsbrytare typ A)
Q0 main switch 4p 25 A, => Q0 huvudbrytare 4p 25 A,
door handle, lockable => dörrvred, låsbart
Group 1 · compressor => Grupp 1 · kompressor
F1  MCB C16 3p => F1  dvärgbr. C16 3p
F2  MCB C10 3p => F2  dvärgbrytare C10 3p
no RCD (see notes) => ej jordfelsbrytare (se noter)
P1 energy meter => P1 energimätare
SDM630 (optional) => SDM630 (tillval)
K1  main contactor => K1  huvudkontaktor
AF09 · coil on sheet 2 => AF09 · spole på blad 2
U1 Coolvert => U1 Coolvert
control terminals => styrplintar
on sheet 2 and 4 => på blad 2 och 4
W02 screened 4G1.5, 4 m => W02 skärmad 4G1.5, 4 m
3~ compressor => 3~ kompressor
APB42, terminal box closed => APB42, kopplingslåda stängd
PE + screen 360° => PE + skärm 360°
Group 2 · immersion heater 3 × 2 kW => Grupp 2 · elpatron 3 × 2 kW
Q2  RCD type A 30 mA 4p => Q2  jordfelsbrytare typ A 30 mA 4p
AC-1 ≥ 20 A, 2-pole, coils sheet 2 => AC-1 ≥ 20 A, 2-pol, spolar blad 2
W03 heat-resistant 5G1.5, 4.3 m · X1:1–6 + PE => W03 värmetålig 5G1.5, 4,3 m · X1:1–6 + PE
Immersion heater head (in the tank) => Elpatronens huvud (i tanken)
θ = element thermostat 75–80 °C (in each element) => θ = elementtermostat 75–80 °C (i varje element)
Overheat cut-out ~90 °C, manual reset: sheet 2 => Överhettningsskydd ~90 °C, man. återst.: blad 2
(prefer one that also breaks the element power) => (helst ett som även bryter elementens ström)
Elements 230 V each, with N. If 400 V elements: => Element 230 V var, med N. Vid 400 V-element:
delta, no N, use 4G1.5 and a 3-pole RCD. => triangel, ej N, 4G1.5 och 3-pol jordfelsbrytare.
PE + tank => PE + tankens
shell 6 mm² => mantel 6 mm²
Group 3 · 230 V auxiliaries => Grupp 3 · 230 V hjälputrustning
F3  RCBO C10 type A 30 mA, 1p+N => F3  personskyddsbrytare C10 typ A 30 mA, 1p+N
(put on L2 or L3 instead if that phase is lighter) => (lägg på L2 eller L3 om den fasen är lägre lastad)
KF: contactor with NC main poles; the blower runs whenever KF is NOT energised (sheet 2). => KF: kontaktor med brytande huvudpoler; fläkten går när KF INTE är spänningssatt (blad 2).
W06 blower 8 m: 1.0 V drop running, 2.9 V at start (1.3 %), fine on 1.5 mm². => W06 fläkt 8 m: 1,0 V fall i drift, 2,9 V vid start (1,3 %), 1,5 mm² räcker.
G2 24 V AC 30 VA, safety => G2 24 V AC 30 VA, skyddstrafo
G3 5 V 15 W, HDR-15-5 (Winsen) => G3 5 V 15 W, HDR-15-5 (Winsen)
Outputs: sheet 4a => Utgångar: blad 4a
230 V only on their inputs => 230 V bara på ingångarna
Notes => Noter
• Only one of compressor > 60 rps and heater steps at a time (16 A feeder). => • Aldrig kompressor > 60 rps och elpatronsteg samtidigt (matning 16 A).
• Group 1 has no RCD: C16 alone must trip, so earth loop < ~1.4 Ω => • Grupp 1 saknar jordfelsbrytare: C16 ska lösa ensam, så slinga < ~1,4 Ω
  at the drive input (measure). Drive leaks > 3.5 mA: two PE in W01. =>   vid omriktarens ingång (mät). Den läcker > 3,5 mA: två PE i W01.
• Phase colours: L1 brown, L2 black, L3 grey, N blue, PE green-yellow. => • Fasfärger: L1 brun, L2 svart, L3 grå, N blå, PE gröngul.
• X1 = numbered terminal row, 400 V half. Pump/blower PE to the earth bar. => • X1 = numrerad plintrad, 400 V-halvan. PE för pumpar/fläkt till jordskenan.
• Everything in this sheet sits in the 400 V half, except the field devices. => • Allt på bladet sitter i 400 V-halvan, utom fältutrustningen.
• K1 drops only on a safety trip; the drive starts and stops the motor. => • K1 faller bara vid säkerhetsutlösning; omriktaren startar/stoppar motorn.
• W01 drop at 16 A: 0.25 V per m (1.9 % at 30 m). Over 45 m: use 4 mm². => • W01 fall vid 16 A: 0,25 V per m (1,9 % vid 30 m). Över 45 m: 4 mm².
1 · Power: 400 V feeder, three groups, 230 V loads => 1 · Kraft: 400 V-matning, tre grupper, 230 V-laster
8 kW R290 brine/water heat pump · wiring diagrams => 8 kW bergvärmepump R290 · kopplingsscheman
Orange dashed tag = not confirmed from a manual: check before wiring => Orange streckad = ej bekräftat i manual: kontrollera före inkoppling
From G1 (sheet 4a): F10 → circuit A, F14 → circuits B, C and the coils. 0 V earthed at one point. => Från G1 (blad 4a): F10 → krets A, F14 → krets B, C och spolarna. 0 V jordad i en punkt.
Every DC coil switched by a relay gets a suppressor (diode or varistor module; AF09 has one built in): it => Varje DC-spole som kopplas av ett relä får transientskydd (diod/varistor; AF09 har inbyggt): det
protects the NORVI relay contacts and keeps switching spikes off the signal wiring. => skyddar NORVI:s reläkontakter och håller kopplingsspikar borta från signalkablarna.
A · hard chain => A · hård kedja
S0 e-stop / => S0 nödstopp /
service switch => servicebrytare
R290 enclosure => R290-låda
B1 HP switch => B1 HP-pressostat
manual reset => man. återställning
B2 LP switch => B2 LP-pressostat
auto, 1.5 bar(g) => auto, 1,5 bar(g)
B3 discharge => B3 hetgas-
stat, opens 120 °C => termostat, 120 °C
W10 7G0.75: each switch on its own pair; => W10 7G0.75: varje brytare på eget par;
series links only at X2 in the cabinet => seriebyglar bara vid X2 i skåpet
(no joints inside the box) => (inga skarvar i lådan)
K1 coil => K1 spole
(main poles sheet 1) => (huvudpoler blad 1)
B · run permit (relay KR) => B · startlov (relä KR)
B4 airflow switch (W19) => B4 flödesvakt (W19)
Huba 630: COM/NO terminals => Huba 630: plint COM/NO
"run" => "drift"
K1 aux 13-14 => K1 hjälp 13-14
KR coil => KR spole
C · fan hold-off => C · fläktspärr
"fan off" => "fläkt av"
K1 aux 23-24 => K1 hjälp 23-24
KF coil => KF spole
KF energised = fan OFF. => KF spänningssatt = fläkt AV.
ESP32 stopped, 24 V gone, or => ESP32 stoppad, 24 V borta eller
any trip in A (K1 aux opens) => utlösning i A (K1 hjälp öppnar)
→ KF drops → blower runs => → KF faller → fläkten går
(NC poles, sheet 1). => (brytande poler, blad 1).
K1 state => K1 läge
K1 aux 33-34 => K1 hjälp 33-34
"chain OK" => "kedja OK"
K1 needs 3 NO aux: => K1 behöver 3 NO hjälp:
built-in 1 NO + a => inbyggd 1 NO +
2 NO front block => frontblock 2 NO
Immersion steps => Elpatronsteg
B5 overheat cut-out => B5 överhettningsskydd
~90 °C, manual reset (W21) => ~90 °C, man. återst. (W21)
K2a coil => K2a spole
K2b coil => K2b spole
K2c coil => K2c spole
One relay per 2 kW step. ESP32 allows => Ett relä per 2 kW-steg. ESP32 tillåter
steps only with compressor off or => steg bara med kompressorn av eller
< 60 rps, tank ≤ 75 °C. => < 60 rps, tank ≤ 75 °C.
Cut-out spare contact → A1 DI5 => Skyddets lediga kontakt → A1 DI5
(X2:57, if the cut-out has one). => (X2:57, om skyddet har en).
KR contacts at the drive => KR-kontakter, omriktaren
4 +24 V out => 4 +24 V ut
10 relay => 10 relä
11 relay => 11 relä
link => bygel
Drive fault relay 10/11: set => Omriktarens felrelä 10/11:
its function to "drive healthy => ställ in "omriktare frisk
= closed" (parameter to find => = sluten" (parametern finns
in the Coolvert guide). => i Coolvert-guiden).
Coolvert terminals 1–11 from => Coolverts plintar 1–11 enligt
the Coolvert User Guide V2.01. => Coolvert User Guide V2.01.
2 · 24 V DC safety chain (circuits A, B, C) and contactor coils => 2 · Säkerhetskedja 24 V DC (krets A, B, C) och kontaktorspolar
ESP32 controller => ESP32-styrning
KR coil, run permit (sheet 2, B) => KR spole, startlov (blad 2, B)
KF coil, fan off (sheet 2, C) => KF spole, fläkt av (blad 2, C)
K2a coil, heater step 1 => K2a spole, elpatron steg 1
Y3 outdoor-coil bypass, ARA643 24 V AC => Y3 förbikoppling utedel, ARA643 24 V AC
K2b coil, heater step 2 => K2b spole, elpatron steg 2
Transistor outputs (open collector) => Transistorutgångar (öppen kollektor)
Digital inputs, 24 V => Digitala ingångar, 24 V
K1 aux 33-34, chain OK => K1 hjälp 33-34, kedja OK
U1 drive relay 10/11 => U1 omriktarens relä 10/11
A3 SEC611 alarm relay => A3 SEC611 larmrelä
B5 cut-out spare contact (if any) => B5 skyddets lediga kontakt (om någon)
Y1 end switch "at A" (if fitted) => Y1 ändläge "i A" (om monterat)
Y2 end switch "at pool" (if fitted) => Y2 ändläge "på pool" (om monterat)
B6 pool flow switch => B6 flödesvakt pool
Buses => Bussar
Modbus: U1 → A3 SEC611 → P1 meter => Modbus: U1 → A3 SEC611 → P1 mätare
from F13 (sheet 4) => från F13 (blad 4)
24 V in => 24 V in
A2 relay module => A2 relämodul
K2c coil, heater step 3 => K2c spole, elpatron steg 3
ch 7 NO => kan 7 NO
Y2 pool valve, Tonhe 3-wire => Y2 poolventil, Tonhe 3-tråds
Y4 radiator shunt OPEN => Y4 radiatorshunt ÖPPNA
Y4 radiator shunt CLOSE => Y4 radiatorshunt STÄNG
K4 coil → M5 cooling pump (opt.) => K4 spole → M5 kylpump (tillval)
M7 heatsink fan 24 V (>55 °C) => M7 kylflänsfläkt 24 V (>55 °C)
spare => ledig
their 24 V coils are switched here, wires pass => deras 24 V-spolar kopplas här, ledarna går
the divider in the one grommet. => genom mellanväggens enda genomföring.
can never be powered together (sheet 4). => och stäng aldrig matas samtidigt (blad 4).
Network commands (no wires): energy controller Shelly-style calls => Nätverkskommandon (inga ledare): energistyrningens anrop i Shelly-stil,
switch id 0–2 heater steps, 3 pool via heat pump, 4 pool above target; => brytar-id 0–2 elpatronsteg, 3 pool via värmepump, 4 pool över börvärdet;
ignored when older than 2 minutes. Home Assistant: pool boost, target, => ignoreras om äldre än 2 minuter. Home Assistant: poolboost, börvärde,
pool filter pump request, alarms. => begäran om poolens filterpump, larm.
DI common: 0 V; field contacts get +24 V from F13. => DI gemensam: 0 V; fältkontakter får +24 V från F13.
3 · Controller: NORVI ESP32 (A1) and relay module (A2), every input and output => 3 · Styrning: NORVI ESP32 (A1) och relämodul (A2), alla in- och utgångar
a · 24 V distribution (24 V half) => a · 24 V-fördelning (24 V-halvan)
0 V → earth bar, one point only => 0 V → jordskena, bara en punkt
F10 1 A → circuit A (K1) => F10 1 A → krets A (K1)
F11 1 A → A3 SEC611 via A4 SP02 => F11 1 A → A3 SEC611 via A4 SP02
F12 1 A → Y1, Y2 Tonhe valves => F12 1 A → Y1, Y2 Tonhe-ventiler
F13 2 A → A1 NORVI, A2, DI field +24 => F13 2 A → A1 NORVI, A2, DI fält +24
F14 2 A → circuits B, C, K2a–c, K3, K4 => F14 2 A → krets B, C, K2a–c, K3, K4
F15 1 A → M7 heatsink fan, G4 24→5 V => F15 1 A → M7 kylflänsfläkt, G4 24→5 V
24 V AC common (N) → Y3, Y4 => 24 V AC gemensam (N) → Y3, Y4
F16 0.5 A → GS1 Winsen only => F16 0,5 A → bara GS1 Winsen
(trim to 5.05 V at the sensor) => (trimma till 5,05 V vid sensorn)
G4 24→5 V (from F15) → BP2 transducer => G4 24→5 V (från F15) → BP2 tryckgivare
b · Y1 DHW valve and Y2 pool valve (Tonhe, 3-wire) => b · Y1 varmvattenventil och Y2 poolventil (Tonhe, 3-tråds)
W17 4×0.75 (7×0.75 with end switches) => W17 4×0.75 (7×0.75 med ändlägesbrytare)
rest wire => viloledare
"A" wire => "A"-ledare
common => gem.
motor + own limit switches => motor + egna gränsbrytare
off = B: tank middle (rest) => av = B: tankens mitt (vila)
on = A: tank top => på = A: tankens topp
wire colours: from the => ledarfärger: enligt
listing / label => annons / märkskylt
W24 4×0.75 (7×0.75 with end switches) => W24 4×0.75 (7×0.75 med ändlägesbrytare)
off = radiators (rest) => av = radiatorer (vila)
on = pool => på = pool
Relay off drives a valve to rest (ESP32 restart or power back: ~5 s). => Relä av kör en ventil till vila (ESP32 startar om eller ström åter: ~5 s).
Power cut or ESP32 dead: they stay put (I2C module keeps its state). => Strömavbrott eller död ESP32: de står kvar (I2C-modulen behåller läget).
Wait 15 s after switching, compressor at minimum. => Vänta 15 s efter omställning, kompressor på minimum.
c · Y3 coil bypass and Y4 radiator shunt (24 V AC) => c · Y3 förbikoppling utedel och Y4 radiatorshunt (24 V AC)
bypass => förbi
coil => batteri
off = coil bypassed (rest) => av = batteriet förbikopplat (vila)
on = coil in the brine => på = batteriet i köldbäraren
ARA643 wire colours / terminals: => ARA643 ledarfärger / plintar:
from the ESBE sheet => enligt ESBE:s blad
open => öppna
close => stäng
Both off = shunt stays put. Reuse the old shunt => Båda av = shunten står kvar. Återanvänd den gamla värmepumpens
motor only if it is 24 V (check label). => shuntmotor bara om den är 24 V (se märkskylt).
d · RS485 buses => d · RS485-bussar
120 Ω on => 120 Ω på
A/B/GND per label => A/B/GND enl. märkning
A/B per label · 120 Ω => A/B enl. märkning · 120 Ω
W09 Li2YCY (TP) 2×2×0.22, 2 m · chain, not a star · screen to earth at A1 only => W09 Li2YCY (TP) 2×2×0.22, 2 m · kedja, inte stjärna · skärm till jord bara vid A1
Winsen line: 2400 baud over 5 m needs no 120 Ω terminator; the port's bias resistors keep it idle. => Winsen-ledningen: 2400 baud över 5 m behöver inget 120 Ω-motstånd; portens bias håller den i vila.
GS1 Winsen ZRT510E-R290 => GS1 Winsen ZRT510E-R290
5-pin XH: pin order per datasheet => 5-polig XH: stift enl. datablad
+5 V from G3/F16 => +5 V från G3/F16
W23 3×2×0.5 screened, 5 m: 2 pairs +5/0 V in parallel, 1 pair A/B · X2:100–106 · M16 gas-tight => W23 3×2×0.5 skärmad, 5 m: 2 par +5/0 V parallellt, 1 par A/B · X2:100–106 · M16 gastät
e · Pump PWM, transducer, temperature sensors => e · Pump-PWM, tryckgivare, temperaturgivare
W15 LiYCY 3×0.5, 3.5 m · X2:60–62 => W15 LiYCY 3×0.5, 3,5 m · X2:60–62
W16 LiYCY 3×0.5, 3.5 m · X2:65–67 => W16 LiYCY 3×0.5, 3,5 m · X2:65–67
PWM in => PWM in
ref => ref
(unused) => (används ej)
feedback => återkoppling
brown PWM in, blue ref, black => brun PWM in, blå ref, svart
feedback: check pump manual => återkoppling: se pumpens manual
YCQB04H50 colours: => YCQB04H50 färger:
from its sheet => enligt dess blad
Temperatures: A6 DS2482-800 (I2C, active pull-up) → four separate daisy-chained 1-wire lines, no long stubs: => Temperaturer: A6 DS2482-800 (I2C, aktiv pull-up) → fyra separata 1-wire-slingor, inga långa grenar:
W20a heat pump 4 m: brine in/out, heating flow/return, cabinet · W20b tank room 5 m: tank top/mid/bottom, shunt supply, => W20a värmepump 4 m: köldbärare in/ut, värme fram/retur, skåp · W20b tankrum 5 m: tank topp/mitt/botten, shunt fram,
free-cooling pair · W20c pool HX 15 m: pool in, HX return · W20d outdoor air 10 m. Each F/UTP CAT6: DQ+GND one pair, => frikylans par · W20c poolväxlare 15 m: pool in, växlarretur · W20d uteluft 10 m. Alla F/UTP CAT6: DQ+GND ett par,
VDD+GND another, screen earthed at the cabinet. X2:80–82 (a), 83–85 (b), 90–92 (c), 93–95 (d). => VDD+GND ett annat, skärmen jordad vid skåpet. X2:80–82 (a), 83–85 (b), 90–92 (c), 93–95 (d).
DS18B20 wire colours red VDD / yellow DQ / black GND: check each batch. => DS18B20 ledarfärger röd VDD / gul DQ / svart GND: kontrollera varje parti.
f · A3 Sanhua SEC611-R6 EEV controller => f · A3 Sanhua SEC611-R6 EEV-regulator
terminals: per the => plintar: enligt
unit label/manual => märkning/manual
24 V from F11 via A4 SP02 supercap => 24 V från F11 via A4 SP02 superkond.
RS485 → W09 chain => RS485 → W09-kedjan
W11 → Y5 DPF coil, 12 V unipolar (5–6 wires) => W11 → Y5 DPF-spole, 12 V unipolär (5–6 trådar)
W12 → BP1 suction YCQB02H18 (4.9 m) => W12 → BP1 sugtryck YCQB02H18 (4,9 m)
W14 → suction NTC (NTC2A1) => W14 → NTC suggas (NTC2A1)
all three unbroken into the enclosure => alla tre obrutna in i lådan
g · X2 terminal row (24 V half), field cables => g · X2 plintrad (24 V-halvan), fältkablar
1–6 W10 B1 HP, B2 LP, B3 discharge stat (pairs) · 7 spare => 1–6 W10 B1 HP, B2 LP, B3 hetgastermostat (par) · 7 ledig
10–12 W19 B4 airflow COM / NO / NC · 20–22 W17 Y1 (+23–26 end switches) => 10–12 W19 B4 luftflöde COM / NO / NC · 20–22 W17 Y1 (+23–26 ändlägen)
55–57 W21 B5 cut-out (+ spare contact) · 60–62 W15 · 65–67 W16 => 55–57 W21 B5 överhettn.skydd (+ ledig kontakt) · 60–62 W15 · 65–67 W16
70–72 W13 BP2 · 73–74 W14 discharge temp · 80–85, 90–95 W20a–d 1-wire => 70–72 W13 BP2 · 73–74 W14 hetgastemp · 80–85, 90–95 W20a–d 1-wire
4 · Field devices: 24 V distribution, valves, pumps, buses, sensors => 4 · Fältutrustning: 24 V-fördelning, ventiler, pumpar, bussar, givare
brine => köldbärar-
pump => pump
heating => värmebärar-
radiator => radiator-
cooling => kyl-
pump (opt.) => pump (tillval)
ejector => ejektor-
blower => fläkt
outdoor => utedelens
coil fan => fläkt
M8: the outdoor unit's own fan if it is a 230 V AC motor (keep its run capacitor), else a 230 V EC fan => M8: utedelens egen fläkt om den är en 230 V AC-motor (behåll driftkondensatorn), annars en 230 V EC-fläkt
at a fixed speed. W29 H07RN-F 3G1.5, 10 m, outdoors; lockable service switch by the unit. => med fast varvtal. W29 H07RN-F 3G1.5, 10 m, utomhus; låsbar servicebrytare vid utedelen.
(fan test, alarms) => (fläktprov, larm)
4 changeover => 4 växlande
B: ESP32 "run", then K1 aux. => B: ESP32 "drift", sedan K1 hjälp.
No routine airing (26 Dec 2026): => Ingen rutinvädring (26 dec 2026):
the leak sensor in the box replaces => läckagesensorn i lådan ersätter
the pre-start purge, so B4 is not in => spolningen före start, så B4 ingår
the run permit; the ESP32 reads it => inte i startlovet; ESP32 läser den
in the weekly fan test and alarms. => i veckans fläktprov och vid larm.
KR: STO, SEC611 run, 2 spare => KR: STO, SEC611 drift, 2 lediga
(Finder 55.34 + socket 94.04). => (Finder 55.34 + sockel 94.04).
not wired => ej kopplad
KR 31-34 → SEC611 RUN input => KR 31-34 → SEC611 ingång RUN
(voltage-free contact, => (potentialfri kontakt,
register 40077 = 1). => register 40077 = 1).
P1-11 = 0 (Modbus): STO is the => P1-11 = 0 (Modbus): STO är enda
only hardware enable, run and => hårdkopplade frigivningen, drift
speed come over Modbus. So STO => och varvtal via Modbus. Därför
stays on KR: no torque without => STO på KR: inget moment utan
the run permit. DI1 is fault reset => startlov. DI1 är felåterställning
in this mode: leave it unwired. => i detta läge: koppla den inte.
Drive crankcase heating needs => Omriktarens vevhusvärmning kräver
STO closed: off (P2-16). => sluten STO: av (P2-16).
B4 airflow switch (fan test, alarms) => B4 flödesvakt (fläktprov, larm)
GS1 Winsen 2400 8N2, via I2C UART A7 => GS1 Winsen 2400 8N2, via I2C-UART A7
16 ch, 24 V DC, DIN => 16 kanaler, 24 V DC, DIN
K5 coil → M8 outdoor coil fan => K5 spole → M8 utedelens fläkt
K3, K4, K5 sit in the 400 V half (230 V contact); => K3, K4, K5 sitter i 400 V-halvan (230 V-kontakt);
100–106 W23 Winsen (3 pairs + screen).  X1 (400 V half): 1–6 W03, 10–21 pumps, blower, outdoor fan => 100–106 W23 Winsen (3 par + skärm).  X1 (400 V-halvan): 1–6 W03, 10–21 pumpar, fläktar
K3 coil via B7 limit thermostat 60 °C on the radiator supply (stops M4 by wire). => K3 spole via B7 gränstermostat 60 °C på radiatorernas framledning (stoppar M4 via ledning).
K3, K4, K5: interface relays, 24 V coil, 230 V 10 A contact (coils: sheet 3, A2 ch 5/6/8). => K3, K4, K5: gränssnittsrelä, spole 24 V, kontakt 230 V 10 A (spolar: blad 3, A2 kanal 5/6/8).
GPIOs: bench-check => GPIO: prova på bänk
Relay outputs, NO (direct ESP32 pins) => Reläutgångar, NO (direkt på ESP32-stift)
M2 brine pump speed PWM => M2 köldbärarpump, varvtal PWM
M3 heating pump speed PWM => M3 värmebärarpump, varvtal PWM
Analog: A8 ADS1115 on I2C, 3.3 V => Analogt: A8 ADS1115 på I2C, 3,3 V
BP2 pressure via 10k/22k divider => BP2 tryck via delare 10k/22k
BT discharge NTC 50k, 10k to 3.3 V => BT hetgas-NTC 50k, 10k till 3,3 V
G4 5 V via 10k/22k (ratiometric) => G4 5 V via 10k/22k (ratiometrisk)
Home Assistant, energy controller => Home Assistant, energistyrning
XL9535 on I2C, 0x20 => XL9535 på I2C, 0x20
(order: bench-check) => (ordning: prova på bänk)
Y1 DHW valve, Tonhe 3-wire => Y1 varmvattenventil, Tonhe 3-tråds
ch 1 CO => kan 1 CO
ch 2 CO => kan 2 CO
ch 3 NO => kan 3 NO
ch 4 CO => kan 4 CO
K3 coil (via B7) → M4 radiator pump => K3 spole (via B7) → M4 radiatorpump
ch 5 NO => kan 5 NO
ch 6 NO => kan 6 NO
ch 8 NO => kan 8 NO
ch 9–10 => kan 9–10
ch 11 CO => kan 11 CO
ch 12–16 => kan 12–16
Shunt interlock: ch 3 OPEN is wired through => Shuntförregling: kanal 3 ÖPPNA går genom
the NC contact of ch 4, so open and close => brytande kontakten i kanal 4, så att öppna
KR, KF and K2a–c are on A1's own relays: an I2C => KR, KF och K2a–c sitter på A1:s egna reläer: ett
relay keeps its state if the ESP32 dies, so => I2C-relä behåller sitt läge om ESP32 dör, så
nothing fail-safe may sit on this module. => inget felsäkert får sitta på den här modulen.
F17 1 A → A2 ch 11 (Y3) and ch 3/4 (Y4) => F17 1 A → A2 kan 11 (Y3) och kan 3/4 (Y4)
Y1 DHW valve · A2 ch 1 => Y1 varmvattenventil · A2 kan 1
Y2 pool valve · A2 ch 2 => Y2 poolventil · A2 kan 2
Y3 bypass, ESBE ARA643 · A2 ch 11 (W18) => Y3 förbikoppling, ESBE ARA643 · A2 kan 11 (W18)
Y4 radiator shunt, 3-point · A2 ch 3 / ch 4 (W27) => Y4 radiatorshunt, 3-punkts · A2 kan 3 / kan 4 (W27)
ch 4 off → its NC feeds ch 3; ch 4 on → close only. => kan 4 av → dess NC matar kan 3; kan 4 på → bara stäng.
Addresses 1 drive, 2 SEC611, 3 meter; 9600 8N1 (Coolvert P6-02 = 0, P6-03 = 0). Bias on A1 (fail-safe). => Adresser 1 omriktare, 2 SEC611, 3 mätare; 9600 8N1 (Coolvert P6-02 = 0, P6-03 = 0). Bias på A1 (felsäker).
A7 RS485 port 2 => A7 RS485-port 2
(WK2132 on I2C) => (WK2132 på I2C)
M2 brine pump · A1 T0.0 => M2 köldbärarpump · A1 T0.0
BP2 discharge · A8 A0 (W13) => BP2 hetgas · A8 A0 (W13)
X2:72 signal → 10k/22k → A8 => X2:72 signal → 10k/22k → A8
Discharge temp · A8 A1 (W14): => Hetgastemp. · A8 A1 (W14):
X2:73–74, NTC 50k, 10k to 3.3 V => X2:73–74, NTC 50k, 10k till 3,3 V
relay out → A1 DI3 => reläutgång → A1 DI3
RUN input ← KR 31-34 (reg 40077 = 1) => ingång RUN ← KR 31-34 (reg 40077 = 1)
30–32 W24 Y2 (+33–36) · 40–42 W18 Y3 · 45–47 W27 Y4 · 48–49 W31 B7 · 50–51 W25 B6 flow => 30–32 W24 Y2 (+33–36) · 40–42 W18 Y3 · 45–47 W27 Y4 · 48–49 W31 B7 · 50–51 W25 B6 flöde
'''

SV = {}
for _row in WORDS.strip('\n').split('\n'):
    _en, _sv = _row.split(' => ')
    SV[_en] = _sv

SHEET = re.compile(r'^Sheet (\d) of 4 · drawn (\S+) · from docs/(\S+)$')
CODE = re.compile(r'[a-z]{2,}')    # texts without two small letters in a row are codes
missing = []


def translate(s):
    """Swedish for one drawing text; codes and already Swedish texts come back unchanged."""
    if s in SV:
        return SV[s]
    m = SHEET.match(s)
    if m:
        return 'Blad {} av 4 · ritat {} · från docs/{}'.format(*m.groups())
    if CODE.search(s) and s not in SV.values() and not s.startswith('Blad ') and s not in missing:
        missing.append(s)
    return s
