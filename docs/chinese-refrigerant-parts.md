# Kinesiska/asiatiska alternativ till köldmediekretsen

Utredning, 2026-12-18.

**Beslut 2026-12-18:** byt till Sanhuas EEV + regulator (DPF 2.0C, SEC611-R6, SP02); behåll kompressorn APB42. README och elplanen är uppdaterade.

Priserna är ungefärliga (1 € ≈ 11,5 kr) och inkluderar moms där en butik visade det.

## Kort svar

Två byten är säkra och sparar några tusenlappar. Kompressorn och säkerhets-
brytarna bör vara kvar som de är. Realistisk besparing: cirka 5–10 tkr av de 30–48 tkr
som köldmediekretsen kostar, inte hälften.

| Del | Valt nu | Kinesiskt/asiatiskt alternativ | Bedömning |
|---|---|---|---|
| EEV + överhettningsregulator | Danfoss ETS 6 + Carel EVD0000E20 (bara regulatorn €469 hos Frigopartners) | Sanhua DPF-T/LPF-T-ventil + SEC61x-regulator | **OK byte.** En sats med ventil, regulator, tryckgivare och NTC kostar €281 hos BRGroup (Litauen). Sparar ~3–5 tkr och tar bort osäkerheten kring EVD/ETS-kompatibilitet. |
| Tryckgivare | Danfoss/Carel | Sanhua YCQB i "HC"-version (kolväte) | **OK byte** om de köps från en EU-återförsäljare. En ingår i Sanhuas sats. |
| Lödda plattvärmeväxlare | Danfoss H62L-CZ / H39L-EZU Micro Plate | Sanhua BPHE (godkänd för R290, PED, upp till 50 bar); Kaori (Taiwan) asymmetriska R290-serie | **Nej (kontrollerat i detalj nedan).** Alla som hittades rymmer mer propan eller har lägre tryckklass. |
| Kompressor | SCI APB42FAAMT (tillverkad i Thailand, ~€400 hos Hawco) | Highly TH WHP10200 tvillingrotary, 41,8 cc, R290, 380 V som tillval | **Nej.** En riktig motsvarighet på papperet, men se varningarna. |
| Torkfilter, synglas | Danfoss DML 033s m.m. | Sanhua torkfilter / synglas | **Inte värt det.** Sparar några hundralappar; Sanhua är bra om det är R290-godkänt, namnlöst är det inte. |
| HP/LP-pressostater | Täta/hermetiska brytare | Billiga kinesiska brytare | **Nej.** De flesta har öppna kontakter (gnistor); inne i A3-lådan måste de vara täta. |

## Plattvärmeväxlarna kontrollerade i detalj (2026-12-18)

**Slutsats: behåll Danfoss H62L-CZ och H39L-EZU.** Ingen modell från Sanhua eller Kaori som hittades har lika liten köldmedievolym tillsammans med tillräcklig tryckklass. Ett byte skulle lägga till ungefär 100–200 g propan (min uppskattning), vilket trycker fyllningen över målet 500 g, för en besparing på kanske 1–3 tkr. Ingen av tillverkarna publicerar priser, så den besparingen är en gissning.

| Modell | Storlek (mm) | Köldmediesida per kanal | Beräkningstryck, köldmediesida | R290 nämnt | Godkännanden | Problem |
|---|---|---|---|---|---|---|
| Danfoss H62L-CZ (nuvarande kondensor) | 524 × 117, anslutningar 470 × 63 | ≈0,038 L (0,57 L för 30 plattor) | 49 bar | Ja | PED Art. 4.3 | – |
| Sanhua S60B | 526 × 119, samma anslutningar | 0,086–0,11 L | 30 bar (50 som tillval) | Anges inte | PED III, UL | Samma yttermått men cirka 2× köldmedievolymen |
| Sanhua S65A (ny värmepumpsmodell) | 535 × 120 | 0,054 L | 32 bar | Ja | PED III, UL | Närmast: cirka +0,25 L (~+45 g) i kondensorn, men 32 bar ger inget utrymme för hållfasthetsprovet på 33 bar |
| Sanhua S40A | 332 × 118 | 0,042 L | 50 bar | Sanhuas egna värmepumpstabeller för R290 använder den | PED III, UL | Mindre plattor, alltså många fler: cirka 1,9× volymen för samma yta |
| Sanhua S20D | 317 × 76 | 0,024 L | 49 bar | Ja | PED III | Små plattor, symmetrisk: cirka 1,7× volymen för samma yta |
| Kaori R020–R095 | olika | 0,009–0,076 L | 30 bar | Ja (bara kondensordiagram) | PED bara på företagsnivå | Symmetrisk, 30 bar, inga förångardata för R290 |
| Kaori B110 (asymmetrisk R290) | 526 × 119 | inte publicerat | 45 bar | Ja | anges inte | Gjord för system upp till 100 kW |

Noteringar:
- Sanhuas egen tabell för R290-värmepumpar sätter en maskin på 10 kW (cirka 40 cc kompressor) på S40AH-24…44 eller S60BH-14…32 plattor. De siffrorna gäller vid 7,2 °C förångning (luftvärmepump). Vår köldbärare vid −6 °C behöver mer yta, så skillnaden i volym blir större.
- Volym per plattyta, köldmediesidan: Danfoss Micro Plate ≈0,7, Sanhua S65A ≈0,95, S40A ≈1,3, S20D ≈1,1 L per m² av en platta (ungefärligt, från yttermåtten).
- Var man köper Sanhua: Sanhua International Europe (Madrid, info@sanhuaeurope.com) eller deras återförsäljarlista; inga butikspriser hittade.

Källor: [Sanhuas BPHE-broschyr 2025-11](https://cdn.sanhuaeurope.co.uk/new_content/static/uploads/files/catalogue/bphe-brochure-english-202511-pdf-1790691172.pdf), [Sanhuas värmepumpskomponenter 2023 (Hawco)](https://www.hawco.co.uk/content/files/brochures/refrigeration/sanhua/sanhua-heat-pump-components-2023-single%20page.pdf), [Sanhua Europes R290-sida](https://www.sanhuaeurope.com/en/products/solutions-for-r290), [Kaoris BPHE-katalog 2024](https://ecotherm.ca/images/sampledata/pdf/kaori/KAORI_BPHE_Catalog-V202401.pdf), [Danfoss H62L-CZ 40 plattor](https://store.danfoss.com/en/p/111B8365).

## Detaljer

### EEV + regulator (Sanhua): rekommenderas
- Sanhuas katalog 2026 anger EEV-serierna DPF-TS/S, DBF och LPF/LPF-T för "brännbara
 köldmedier som R32, R290", MOP 49 bar, med kapacitetstabeller för R290. PED/LVD-
 försäkringar anges för ventilerna.
- Regulatorerna SECR03/04/05/06, SEC61 och SEC711 anger R290. Modbus RS485 finns på SEC611-R6/
 SEC612-R6 och SEC711 (behövs så att den överordnade styrningen kan läsa överhettningen).
- Regulatorn är bara CE-märkt för EMC och har reläer: den ska sitta i elektronikskåpet,
 precis som Carel-regulatorn skulle ha gjort.
- Satsen från BRGroup är dimensionerad för ett större system (LPF52). För 8 kW R290, välj ett mindre
 DPF/LPF-T-säte ur kapacitetstabellen för R290 och be återförsäljaren om den satsen.
- Äkta Sanhua-regulatorer finns på eBay från säljare i Shenzhen (~$150), men förfalskningar och
 gammal firmware är en risk. Köp från en EU-återförsäljare.

### Lödda plattvärmeväxlare
- Sanhua uppger att deras BPHE-serie är PED-certifierad, upp till 50 bar, godkänd för R290. Modelldata
 för små storlekar är inte offentliga; det kräver offert/urval från Sanhua.
- Kaoris asymmetriska R290-modell (B110) är för upp till 100 kW, för stor. Mindre modeller från
 Kaori behöver kontrolleras.
- Varning för namnlösa växlare: symmetriska kanaler rymmer mer köldmedium, vilket trycker
 fyllningen mot gränsen 500 g; lödkvalitet och tryckklass är okända.
- Ett byte ändrar också anslutningarnas lägen i CAD-modellen.

### Kompressor (Highly): rekommenderas inte
- Highlys lista över inverterrotary för R290 innehåller TH WHP10200PSDPC9KQ, 41,8 cc tvilling,
 ~10 kW värme vid 60 rps; området är 15–120 rps, vatten upp till 75 °C, 380 V
 trefas som tillval.
- Varningar:
 - Säljs till fabriker, inte till privatpersoner. Enstaka exemplar på Alibaba är grå marknad,
 ofta R410A/R32-versionen, utan garanti.
 - Omriktaren måste känna till exakta motordata. Kinesiska rotarykompressorer levereras oftast med ett
 matchande drivkort; Coolvert har ingen inställning för dem. Fel data kan få motorn att stanna eller
 skada den.
 - Rotarykompressorns skal arbetar vid högt tryck, så mer propan löser sig i oljan: större
 fyllning för samma krets.
 - Arbetsområde, hetgasgräns och oljedata är inte offentliga.
- APB42 är redan tillverkad i Asien och billig. Behåll den.

### Säkerhetsbrytare
- Inne i lådan får det inte finnas någon gnistkälla. Behåll täta/hermetiska HP/LP-pressostater
 av känt märke. Billiga kinesiska har oftast öppna kontakter.

## Källor
- Sanhuas standardkatalog 2026: https://refindustry.com/wp-content/uploads/2026/11/standard-catalogue-2026-ca-std-en-r2611-pdf-1794301610.pdf
- Sanhua SEC-regulator: https://www.zjshc.com/en/product/info-10146.html
- Sanhuas EEV-sats hos BRGroup: https://brgroup.eu/en/automation/3874-eev-kit-sek52-01-5-8-5-8-10142003002.html
- Carel EVD0000E20 hos Frigopartners: https://frigopartners.com/carel-eev-driver-evd0000e20-expansion-valve-driver-evd-rs485-modbus
- Sanhuas lansering av BPHE: https://refindustry.com/news/new-items/sanhua-launches-braze-plate-heat-exchangers-bphes/
- Kaoris asymmetriska BPHE för R290: https://archive.hydrocarbons21.com/articles/10140/kaori_launches_asymmetric_r290_heat_exchanger
- Highlys lista över R290-rotary: https://joap.dk/wp-content/uploads/2024/01/Highly-Rotary-R290-Compressors.pdf
- Highlys värmepumpskompressorer: https://naturalrefrigerants.com/product/compressors-for-heat-pump-space-heating/
- Sanhua SEC611 på eBay (säljare i Kina): https://www.ebay.de/itm/375618971340
