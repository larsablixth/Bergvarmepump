# Kontroll av beräkningarna (24 dec 2026)

Alla huvudsiffror har räknats om från grunden, med propanens egenskaper från CoolProp och tillverkarnas datablad. Skriptet är [`scripts/heatpump_calc.py`](../scripts/heatpump_calc.py); det skriver ut de beräknade siffrorna nedan. Inget här är uppmätt på en verklig maskin.

**Resultat:** kompressorn, båda plattvärmeväxlarna, expansionsventilen, rören och flödena är rätt för 8 kW. Fyra saker var fel eller för optimistiska: varmvatten till 60 °C vid högt varvtal, propanfyllningen, rummets öppningar i kontrollen utan fläkt och inställningen av LP-pressostaten.

**Inställningar som ändrades samma kväll** i alla dokument: tankstopp 57 °C i stället för 60 °C med långsamt slut, LP-pressostat 1,5 bar(g), överhettning 5 K vid alla varvtal, torkfilter DML 033s i stället för 083s. De är lätta att ändra tillbaka så länge inget är byggt.

## Bekräftat

| Vad | I dokumenten | Kontrollerat | Bedömning |
|---|---|---|---|
| Varvtal för 8 kW, B0/W35 · W45 · W55 | 66 · 72 · 78 rps | 67 · 74 · 79 rps | OK |
| Varvtal vid kallaste gränsen, B−5/W35 · W45 | 79 · 86 rps | 81 · 87 rps | OK, inom taket på 90 rps |
| COP, B0/W35 · W45 · W55 | 4,5 · 3,2 · 2,4 | 4,4 · 3,1 · 2,2–2,4 | OK. SCI:s egna data är ± 5 % |
| Lägsta värmeeffekt, 15 rps B0/W35 | 1,75 kW | 1,85 kW | OK |
| Flöde köldbärare och vatten | 1,9 och 1,4 m³/h | 1,9 och 1,4 m³/h | OK |
| Kondensor H62L-CZ-30 | behöver 0,75–0,9 m² | har 1,74 m² | Gott om yta |
| Förångare H39L-EZU-36 | behöver 0,8–1,0 m² | har 1,33 m² | Räcker |
| Expansionsventil DPF 2.0C | "cirka 13 kW" (uppskattning) | cirka 15 kW, används till 9–62 % | Rätt storlek |
| Sug 5/8", hetgas 3/8", vätska 5/16" | 0,10 · 0,18 · 0,05 K per meter vid 8 kW | 0,10 · 0,21 · ungefär samma | OK |
| Oljeretur i 5/8" vid 15 rps | precis på gränsen | 3,1–3,9 m/s mot 3,2 | OK bara för att röret lutar mot kompressorn och oljeboosten körs |
| Luftflöde för 400 g · börvärde | 316 m³/h · 53 Pa | 316 m³/h · 50 Pa | OK |
| Propan som gör lådan på 0,43 m³ brännbar | 16 g | 16 g | OK |

Plattyta: Danfoss typnummer anger ytan per platta i 1/1000 m² (H62 = 0,062, H39 = 0,039), och de två yttersta plattorna räknas inte. Ventilens siffra kommer från Sanhuas katalog 2026 (R290, 5/38 °C, 14,9 kW för 2.0C). Tabellen kom ut som ren text utan tydliga kolumner, så be återförsäljaren bekräfta den.

Inte kontrollerat igen: analysen av borrhålet och utedelens årliga tillskott (3–8 MWh), eftersom de bygger på loggade data från den gamla värmepumpen. Batteriets tillskott per temperatur i tabellen stämmer.

## Rättat

### 1. Varmvatten: 60 °C går inte att nå vid 65–80 rps

Den gamla beräkningen lät vatten på cirka 60 °C värma en tank till 60 °C. Vattnet i slingan måste vara varmare än tanken, och ju mer effekt, desto varmare. Med en slinga på 2 m² (värmeövergång 500–700 W/m²K, en gissning) och kondensering vid 63 °C:

| Varvtal | Värme | Tanken når |
|---|---|---|
| 70 rps | 5,9 kW | 53–55 °C |
| 50 rps | 4,2 kW | 56–57 °C |
| 30 rps | 2,5 kW | 58–59 °C |
| 20 rps | 1,8 kW | 59–60 °C |

Att hålla 70 rps hela vägen till 60 °C skulle kräva kondensering nära 70 °C. Det är precis vid nedrampningen vid 25 bar(g), och hetgasen skulle troligen passera stoppet vid 120 °C. Hetgastemperaturen är den osäkraste siffran här: vid 63 °C kondensering hamnar den någonstans mellan 93 och 131 °C, eftersom SCI inte publicerar data vid det tryckförhållandet. Verkningsgraden i den punkten är COP 1,8–2,2.

**Ny inställning:** ladda vid 65–80 rps upp till cirka 50 °C i tanken, sänk sedan varvtalet stegvis till 25–30 rps och stoppa kompressorn vid cirka 57 °C. Elpatronen kan ta de sista graderna när det önskas. En slinga på 3 m² ger 1–2 °C till.

**Har 57 °C betydelse för legionella?** Lite. Legionella växer vid 20–45 °C. Vid 50 °C sjunker antalet till en tiondel på cirka två timmar, och snabbare däröver, så vatten som verkligen håller 57 °C dödar den. Men de svenska byggreglernas allmänna råd (rådstext, inget krav) är minst 60 °C i en tank med stillastående vatten, och 57 °C ligger under det. Vattnet under slingan är svalare med båda inställningarna. När tanken töms och fylls varje dag är risken låg. För att följa rådet, låt elpatronen lyfta tanken från 57 till 60 °C: cirka 1 kWh för 300 L varje gång. Det är inte påslaget i konstruktionen. Den enstaka höjningen till 65 °C efter lång frånvaro står kvar.

### 2. Propanfyllning: 210–430 g, inte 190–390 g

Den gamla tabellen använde 0,4 L per växlare; de valda rymmer 0,57 och 0,48 L. Den gav också torkfilter, synglas och ventil 0,05 L tillsammans, men enbart DML 083s rymmer 0,114 L, cirka 54 g.

| Del | Före | Nu |
|---|---|---|
| Kondensor, 0,57 L | 60–80 g | 70–110 g |
| Förångare, 0,48 L | 25–40 g | 20–45 g |
| Vätskeledning, 1 m 5/16" | 15 g | 15 g |
| Torkfilter DML 033s, synglas, ventil | 20–25 g | 30–35 g (60–65 g med det gamla 083s) |
| Gasrör | 4 g | 4 g |
| Gas i kompressorn (gissning, oförändrad) | 30–100 g | 30–100 g |
| Propan i oljan (gissning, oförändrad) | 40–120 g | 40–120 g |
| **Totalt** | **190–390 g** | **cirka 210–430 g, mitten 320 g** |

Ventilationen är dimensionerad för högst 400 g, så toppen av spannet ryms inte längre.

**Ny del:** det mindre torkfiltret DML 033s (0,051 L, 023Z4555, samma 3/8"-anslutningar). Med 083s skulle summan bli 240–460 g. Danfoss anger 14,6 kW på R290 för 033s; den här maskinen behöver cirka 6,5 kW. Håll 400 g som absolut stopp vid fyllning. Om kretsen behöver mer, bevisa mer luftflöde först (450 g kräver 355 m³/h).

### 3. Kontrollen utan fläkt: rummets öppningar var cirka 100 gånger för små

Standardens formel har faktorn **104**. Den hade lästs som 10⁴ (10 000). Kontrollerat mot en tabell i en Daikin-manual (R32, 3,25 kg, 4 m², gas utsläppt vid 1,66 m): Daikin säger 419 cm², formeln med 104 ger 444 cm².

| 390 g, rum på 8 m² | Skrivet tidigare | Rätt |
|---|---|---|
| Gas utsläppt i golvnivå (0,6 m) | 85 cm² | **cirka 8 000 cm²** |
| Tätt kar, gas utsläppt vid 1,0 m | 55 cm² | **cirka 5 300 cm²** |

En 2 cm springa under dörren är cirka 160 cm², så den gör inte att källaren räknas som ett rum. **Alternativet utan fläkt med dörrspringa är uteslutet.** Den valda lösningen (ejektor och sensor) bygger inte på det.

### 4. LP-pressostat: 0,5 bar(g) är för lågt

Dimensioneringen sa 1,5 bar(g), den senare elplanen säger 0,5. SCI tillåter inte lägre än 0,7 bar(g). Vid 0,5 bar(g) förångas propanen vid −33 °C, långt under köldbärarens fryspunkt.

**Ny inställning:** 1,5 bar(g), vilket är −19 °C. Den kallaste tillåtna driften (köldbärare ut −10 °C) är cirka 2,1 bar(g), så den löser bara ut vid ett verkligt fel. Om den löser ut vid kallstarter, gå till 1,0.

### 5. Mindre punkter

- **Överhettning vid låga varv.** Tabellen begärde 6–8 K under 25 rps. Överhettningen kan aldrig bli större än köldbärare in minus förångningstemperaturen, så det skulle tvinga förångaren 2–4 K kallare och kosta ungefär 5–15 % i COP. **Ny inställning:** 5 K vid alla varvtal, mer bara om ventilen pendlar.
- **Köldbärarens styrka.** 28 % etanol räknat på *vikt* fryser vid −18 °C. 28 % räknat på *volym* är bara 23 viktprocent och fryser nära −14 °C, för nära förångarens −13 °C vid stoppet på −10 °C. Mät den befintliga köldbäraren; sikta på en fryspunkt på −17 °C eller lägre.
- **Förångarens inlopp** är en lödmuff på 8,2 mm (cirka 5/16"), inte 1/4". Kondensorns vätskeutlopp och ventilen är 1/4", och torkfiltret är 3/8" (1/4" finns), så det behövs några förminskningar.
- **Flödesvakten i stycklistan** sa 85 Pa (inställningen för 500 g). Inställningen för 400 g är cirka 53 Pa.

## Är fläkten stark nog för ejektorn?

**Troligen nätt och jämnt, men utan marginal.** Tillverkaren publicerar ingen tryckkurva för Unicraft RV 230, så det beror på dess högsta tryck. Kanalförlusterna är handuppskattningar, utan backspjället.

| Fläktens högsta tryck | Luft som sugs ur lådan | Räcker för |
|---|---|---|
| 600 Pa | 315 m³/h | strax under 400 g |
| 700 Pa | 330 m³/h | 400 g, ingen marginal |
| 850 Pa | 350 m³/h | 400 g |
| 1 000 Pa | 370 m³/h | 400 g med önskad marginal |

En 0,75 kW-fläkt i den storleken når normalt 850–1 000 Pa (en gissning från fläkthjulets storlek). Börja provet med ett munstycke på 70–75 mm. Fråga Stürmer om trycket **vid 450–500 m³/h**: 570 Pa är godtagbart, 700 Pa är bra. Den tidigare frågan (800–1 000 Pa vid 300–400 m³/h) gällde fel luftflöde. Provet på den tomma lådan avgör fortfarande.

## Källor

- [Datablad SCI APB42FAAMT](https://www.hawco.co.uk/product/attachment/APB42FAAMT/42CC_R290_3-Phase_Inverter_Scroll_Compressor_SCI_APB42FAAMT_Datasheet_2024.pdf)
- [Datablad Danfoss H62L-CZ](https://assets.danfoss.com/documents/latest/401017/AI488429773797en-000101.pdf), [datablad H39L-EZU](https://assets.danfoss.com/documents/latest/432493/AI488930001862en-000101.pdf), [datablad torkfilter DML](https://assets.danfoss.com/documents/457812/AI192386435941en-001405.pdf)
- [Sanhuas katalog 2026](https://refindustry.com/upload/sanhua_standard-catalogue-2026-02.pdf)
- [WKO:s sammanfattning av IEC 60335-2-40](https://www.wko.at/sbg/gewerbe-handwerk/sanitaer-heizung-lueftung/info-nr.-46c-2--iec-60335-2-40-rlv--formeluebersicht--03.12..pdf), [Daikin-manual med tabell över öppningsytor](https://www.daikin.eu/content/dam/document-library/installation-manuals/heat/air-to-water-heat-pump-mid-temperature/elvh-e6v/ELVH-E6V.ELVH-E9W.ELVX-E6V.ELVX-E9W_Installation%20manual_4PEN708472-1A_English.pdf)
- [Handbok om legionella i vatteninstallationer](https://www.in.se/globalassets/dokument/installationsteknik/publik/legionella-risker-i-vatteninstallationer.pdf) (tillväxt, avdödningstider, rådet om 60 °C)
- [Danfoss DML 033s](https://store.danfoss.com/en/p/023Z4555)
- [Unicraft RV 230](https://www.stuermer-machines.com/product/metalworking-machines-benders/rv-230-6264230/)
