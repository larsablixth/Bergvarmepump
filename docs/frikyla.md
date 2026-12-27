# Frikyla från borrhålet (26 dec 2026)

På sommaren är berget kallare än huset. Frikyla pumpar upp den kylan till en fläktkonvektor på övervåningen medan kompressorn står still. Bara två pumpar och en fläkt drar el.

**Läge:** förslag, tänkt med en fläktkonvektor på övervåningen, cirka 3 m ovanför värmepumpen. Siffrorna är beräknade, inte uppmätta.

## I korthet

- **Räkna med cirka 2 kW kyla**, mellan 1,7 och 3 kW beroende på hur varmt borrhålet är. Det kyler ett stort rum eller en öppen övervåning. Det kyler inte hela huset, och stängda rum får inte mycket.
- **Driften kostar nästan ingenting:** cirka 100–150 W för pumparna och fläkten (uppskattning).
- **Förbered nu, gör klart senare.** Montera två T-rör och tre ventiler i köldbärarröret medan värmepumpen byggs (cirka 500–800 kr). Resten kan läggas till vilken sommar som helst utan att tömma borrhålskretsen.
- **Hela satsen kostar cirka 5 000–11 000 kr plus fläktkonvektorn,** med 8 000 kr som mitt. En begagnad fläktkonvektor kostar kanske 1 500–3 000 kr, en ny ungefär 7 000–15 000 kr.
- **En vanlig luft/luft-värmepump är den ärliga konkurrenten:** cirka 12 000–25 000 kr installerad för en enkel eller medelgod, med mer kyla (3–3,5 kW). Frikyla är vettigt om en billig begagnad fläktkonvektor dyker upp, eller för att det är tyst och delarna är enkla. Det betalar inte tillbaka sig genom lägre elförbrukning.

## Hur kallt är borrhålet på sommaren?

Sommardata från den gamla värmepumpens köldbärare ger bara en grov bild, eftersom den sällan gick på sommaren. Den visar inte direkt vad köldbäraren håller under jämn kylning. En rimlig gissning är 7–9 °C i början av en värmebölja. Kylningen värmer dessutom hålet: vinterdatan ger cirka 1,4 K per kW jämn last, så 2 kW i 12 timmar om dagen ger cirka 1,5 K mer efter en vecka. **Räkna med 8–11 °C.** För att mäta det: kör bara den gamla värmepumpens köldbärarpump några timmar på sommaren och läs av köldbärarens temperatur.

Värmen går inte till spillo. Den hamnar i berget, som vilar då. Hålet återhämtar sig ändå varje sommar, så räkna inte med någon vinst på vintern.

## Kyleffekt

Beräknat för en väggenhet märkt 3,45 kW på medelhög fläkthastighet (Aermec FCW422, vatten 7/12 °C, rum 27 °C), i ett rum på 26 °C och 50 % luftfuktighet, med plattvärmeväxlaren som beskrivs nedan:

| Köldbärare från berget | Vatten till fläktkonvektorn | Kyla totalt | Varav sänker temperaturen |
|---|---|---|---|
| 6 °C | 8,2 °C | 3,1 kW | 2,2 kW |
| 8 °C | 9,9 °C | 2,6 kW | 2,0 kW |
| 10 °C | 11,6 °C | 2,2 kW | 1,8 kW |
| 12 °C | 13,2 °C | 1,7 kW | 1,6 kW |

Resten av kylan torkar luften, vilket också gör det skönare. Välj en enhet märkt **minst 3,5 kW kyla vid 7/12 °C på medelhög hastighet**. En mindre (märkt 2,4 kW) ger bara cirka 1,5 kW här. Beräkningen finns i [`scripts/frikyla_calc.py`](../scripts/frikyla_calc.py).

## Så kopplas den in

```
 från berget ── smutsfilter ──┬── V1 (förbikoppling) ─┬── förångare ── utedelen förbikopplad ── till berget
 │ │
 V2 V3
 └── plattvärmeväxlare ──┘
 │ │
 separat liten krets: pump ··· upp till fläktkonvektorn, övervåningen, och tillbaka
```

- **En plattvärmeväxlare skiljer borrhålet från fläktkonvektorn.** Köldbäraren kan föra med sig propan om en platta i förångaren någon gång spricker. Med en egen krets når den köldbäraren aldrig ett boningsrum, och det gör inte heller dess etanol. Växlaren kostar cirka 15–20 % av kylan, vilket är värt det.
- **Den sitter på röret som kommer från berget**, före förångaren, utanför propanlådan. När värmepumpen gör varmvatten eller värmer poolen samtidigt värmer husets värme köldbäraren, och pumpen arbetar lite effektivare.
- **V1–V3 är vanliga handventiler som vrids två gånger om året.** Ingen motorventil behövs.

| | V1 förbikoppling | V2 in | V3 ut |
|---|---|---|---|
| Förberett, ingen växlare än | öppen | stängd och pluggad | stängd och pluggad |
| Sommar | **stängd** | **öppen** | öppen |
| Vinter | **öppen** | **stängd** | öppen |

- På vintern har växlaren inget flöde, så den kostar inget och kan inte frysa. V3 står öppen så att ingen köldbärare stängs in mellan två stängda ventiler.
- **Stäng aldrig V1 när V2 är stängd.** Då stannar hela köldbärarflödet. Sätt en märkbricka på spakarna.
- **Fläktkonvektorns krets innehåller cirka 30 % propylenglykol** (cirka 10 liter totalt). Om någon glömmer ventilerna på hösten skulle köldbärare på −8 °C annars frysa vattnet och spränga växlaren.
- **Rör:** minst 20 mm innerdiameter (22 mm koppar eller PEX 25) vid cirka 0,6 m³/h. Det ger cirka 0,3 kPa per meter. Med 2 × 10 m rör, fläktkonvektorn (cirka 27 kPa) och växlaren (cirka 10 kPa) behöver pumpen cirka 45–50 kPa, eller 5 m. Ett 16 mm rör kostar tre gånger så mycket tryck per meter.
- **Höjden på 3 m är inget problem**, eftersom kretsen är sluten. Ge den ett litet expansionskärl (8 L), en säkerhetsventil på 3 bar, en manometer, en påfyllningsventil och en avluftare högst upp. Fyll till cirka 1 bar.

## Kondens

Rumsluft på 26 °C och 50 % luftfuktighet droppar på allt som är kallare än cirka 15 °C, och vid fuktigt väder redan under 18 °C. Rören håller 9–15 °C, så:

- **Isolera varje del av kretsen** med cellgummi med slutna celler (typ Armaflex, 13–19 mm) och limma alla skarvar. Oisolerade ställen inne i en vägg ger rötskador.
- **Fläktkonvektorn måste ha dropptråg och avlopp.** Räkna med upp till cirka 1 liter i timmen. Dra avloppet ner längs rören med jämnt fall till golvbrunnen i källaren, och låt det sluta öppet ovanför den. Då behövs ingen kondenspump.
- **Skicka inte kallt vatten till radiatorerna.** De har inga dropptråg, och rören till dem är inte isolerade för kyla. Ventilerna ovan håller de två systemen helt åtskilda.
- **Pumpen:** vanliga cirkulationspumpar (typ Grundfos ALPHA1) tillåter vatten ner till 2 °C, men tillverkaren kräver att vattnet är varmare än rummet så att elektroniken hålls torr. Använd en pump klassad för kyla, till exempel en köldbärarpump från en skrotad värmepump, och sätt den på returröret, som är varmast.

## Styrning

ESP32:an sköter det, och Home Assistant skickar "kyla önskas" utifrån rumstemperaturen. Fläktkonvektorn behåller sin egen termostat och sina fläkthastigheter.

| Regel | Värde (utgångspunkt) |
|---|---|
| Kyla tillåten | Utomhusmedel över 24 h över 15 °C, och radiatorerna används inte |
| Start | Rummet över 25 °C (ställbart i Home Assistant) |
| Stopp | Rummet under 23,5 °C, eller ingen signal från Home Assistant på 10 minuter |
| Under drift | Köldbärarpump vid cirka 1,2 m³/h, kylpump på, utedelen förbikopplad |
| Stopp, för kallt | Vattnet till fläktkonvektorn under 5 °C: kylpumpen av tills det är över 7 °C |
| Ingen nytta | Köldbärare in varmare än 16 °C i 30 minuter: stoppa och meddela Home Assistant |
| Ventilkontroll | Vattnet till fläktkonvektorn sjunker inte inom 15 minuter: "kontrollera sommar-/vinterventilerna" |

**Tre befintliga regler behöver ändras:**

1. **Läckagelarmet får inte misstolka den kalla förångaren.** I dag räknas ett stilleståndstryck under det som lådans temperatur ger som propanläcka och startar fläkten. När kall köldbärare rinner genom en vilande förångare kondenserar propanen där, och trycket sjunker helt normalt: från cirka 7,8 bar(g) vid 22 °C till cirka 5,0 bar(g) vid 8 °C. Så medan köldbärarpumpen går, och tills köldbärarrören har värmts upp igen, jämför i stället med **den kallaste köldbärartemperaturen minus 2 K**. Propansensorn i lådan, regeln om snabbt tryckfall (0,5 bar/s) och LP-pressostaten (1,5 bar(g)) är oförändrade. Den här regeln behövs varje gång köldbärarpumpen går utan kompressorn, även när utedelen återladdar borrhålet.
2. **Utedelen får inte värma borrhålet vid varmt väder.** På sommaren kan den föra ner 3–6 kW värme i berget, vilket skulle göra slut på kylan. Från juni till augusti är den förbikopplad när köldbärare in är över 8 °C, och alltid medan kylan går.
3. **Poolvärmen får gå medan kylan går.** Då hamnar värmen från övervåningen i poolen, och den kallare köldbäraren kyler bättre. Tillåt poolläge med utedelen förbikopplad när kylan är på och köldbärare in är minst 5 °C. Ordningen är fortfarande varmvatten, husvärme, pool.

Efter kylning ligger flytande propan i förångaren. Starta kompressorn som vanligt (ingen vädring; läckagesensorn måste vara frisk), sedan 30 rps de första 2 minuterna med överhettningsregulatorn i drift.

**Tillägg på elsidan:** relämodulens kanal 6 driver ett litet relä K4 i 400 V-halvan, som kopplar kylpumpen (kabel W28, 3G1.0). Två DS18B20-givare sitter på kretsens fram- och returledning, på den befintliga 1-wire-bussen. Fläktkonvektorn använder ett vanligt 230 V-uttag.

## Delar

Priserna är inklusive moms. "≈" är en uppskattning, inte ett butikspris.

| Del | Krav | Pris |
|---|---|---|
| **Förbered nu** | | |
| 2 T-rör och 3 kulventiler, 2 proppar | DN25, PN10, mässing eller rostfritt, för köldbärare på −8 °C, långa spakhalsar för isoleringen | ≈ 500–800 kr |
| **Lägg till när det önskas** | | |
| Lödd plattvärmeväxlare | ≈ 1 m², cirka 30–40 plattor, 1" anslutningar, högst 10–15 kPa vid 1,9 m³/h, godkänd för minst 6 bar | ≈ 1 500–2 500 kr |
| Pump till kretsen | 0,6 m³/h vid 5 m, klassad för kallt vatten | 0–500 kr begagnad, ≈ 1 700–3 500 kr ny |
| Expansionskärl 8 L, säkerhetsventil 3 bar, manometer, påfyllningsventil, avluftare | | ≈ 600–1 000 kr |
| Rör, cirka 2 × 10 m, och kopplingar | 22 mm koppar eller PEX 25 | ≈ 1 000–1 500 kr |
| Cellgummiisolering, avloppsrör | 13–19 mm | ≈ 600–1 000 kr |
| Propylenglykol, cirka 3 L koncentrat | | ≈ 200–300 kr |
| Relä K4, 2 givare, kabel W28 | | ≈ 300–400 kr |
| **Fläktkonvektor för kyla** | Minst 3,5 kW kyla vid 7/12 °C på medelhög hastighet, 2-rörs, högst 30 kPa, dropptråg och avlopp | ≈ 1 500–3 000 kr begagnad, ≈ 7 000–15 000 kr ny |

- **Sök på Blocket efter** "fläktkonvektor kyla", "fancoil" och "kylkonvektor". Hoppa över "fläktluftvärmare" och billiga fläktkonvektorer utan dropptråg, eftersom de bara är för värme. Innedelen från en vanlig luftkonditionering passar inte; den är gjord för köldmedium.
- **Kontrollera styrningen:** vissa enheter vägrar kyla om vattnet är över en fast gräns. Manualen till Aermec FCW nämner en vattengräns på 15 °C. Enheten måste godta vatten upp till cirka 16 °C.
- De billiga växlarna från Wiltec/Hrale (från cirka 80 €) duger inte: säljaren uppger att de bara är godkända för 0,5 bar i Europa.

## Kvar att kontrollera

- [ ] Köldbärarens temperatur på sommaren med bara köldbärarpumpen igång.
- [ ] Märkskylten på den gamla värmepumpens köldbärarpump: den måste också klara växlaren, cirka 10–15 kPa extra på sommaren.
- [ ] Rörvägen från värmepumpen till övervåningen, dess verkliga längd och var fläktkonvektorn ska hänga.
- [ ] En golvbrunn i källaren för kondensvattnet.

## Källor

- [Tekniska data för Aermec FCW](https://nit.lt/wp-content/uploads/2017/10/Fankoilai-FCW-Aermec.pdf) och [svensk montageanvisning för FCW](https://www.rinkabyror.se/files/dokument/Montageanvisning%20FCW.pdf)
- [NIBE F1155, frikyla](https://www.manualslib.com/manual/1730506/Nibe-F1155.html?page=19): fläktkonvektorer, dropptråg och avlopp, isolerade rör; [NIBE PCS 44 kylsats](https://www.manualslib.com/manual/1659655/Nibe-Pcs-44.html)
- [Tekniska data för Grundfos ALPHA1 L](https://manualslib.mx/manual/418487/Grundfos-Alpha1-L.html?page=17): vatten 2–95 °C och varmare än rummet; [prisexempel på ALPHA1](https://www.pumpa.eu/en/alpha1-25-60-180-220-240v-9h-ac0/)
- Priser på fläktkonvektorer: [VVSOutlet](https://www.vvsoutlet.se/kategori/varme-kyla/uppvarmning/flaktluftvarmare-och-flaktkonvektorer) (vattenburna 6 600–15 200 kr för väggmodeller, kyla inte bekräftad för var och en), [Energiefluss24](https://www.energiefluss24.de/geblaesekonvektoren) (800–2 000 €)
- Priser på luft/luft: [Bygghemma](https://www.bygghemma.se/reportage-och-guider/sa-mycket-kostar-en-luftvarmepump-i-pris-och-installation/) (aggregat 8 000–35 000 kr, installation 4 000–8 000 kr)
- [Wiltecs växlarsida med uppgiften om 0,5 bar](https://www.wiltec.de/en/hrale-stainless-steel-heat-exchanger-50-plates-max.-90-kw-plate-heat-exchanger/50675)
