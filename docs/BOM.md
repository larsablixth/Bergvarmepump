# Stycklista (BOM) med köplänkar

Version: 24 dec 2026, eftermiddag (verkliga priser för omriktare, skåp, jordfelsbrytare, ställdon; tillvalsdelar borttagna ur totalsumman; 24 dec kväll: frånluftsfläkten räknas som en ny ATEX-fläkt medan billigare alternativ övervägs). Den här listan ersätter de utspridda deltabellerna i `design-sizing.md` och `electrical-wiring-plan.md` där de skiljer sig. Den följer det som gäller nu: EEV och regulator från Sanhua, kompressorn APB42, Danfoss Micro Plate-värmeväxlare, mindre låda, ingen gasdetektor.

**Så läser du länkkolumnen**

- ✅ = jag öppnade sidan 20 dec 2026 och den visar exakt den här delen (pris visas om butiken anger ett).
- 🔎 = hittad i en sökning, sidan inte öppnad, eller så är det en sök-/kategorisida. Kontrollera artikelnumret före beställning.
- ❓ = ingen butik hittad. Be leverantören om offert.

Priserna är i svenska kronor inklusive 25 % moms om inget annat står i rutan. "≈" betyder min uppskattning, inte ett butikspris. Omräkning med £1 ≈ 13,3 kr och €1 ≈ 11,5 kr. Verktyg är inte med (verktygen lånas). Ahlsell används avsiktligt inte.

Varje del på propansidan måste vara klassad för R290 och PS ≥ 30 bar(g) på högtryckssidan.

---

## 1. Kompressor (modul 1, tillsammans med köldmediekretsen)

| Del | Artikelnummer | Anslutningar | Tryckklass | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| BLDC-scrollkompressor, 42 cc, R290, ATEX-avskild elanslutning | ME-SCI **APB42FAAMT** | Sug-/hetgasstutsar: måtten står inte i databladet, fråga säljaren (rörplanen antar 5/8" sug, 3/8" hetgas) | Max 31,5 bar(g) kondensering | 1 | €709 exkl. moms (€843,71 med tysk moms); ≈ 11 000–12 000 kr levererad med 25 % svensk moms och uppskattad frakt €75–150 (står inte i deras prislista) | ✅ [Frigopartners](https://frigopartners.com/mitsubishi-siam-inverter-scroll-compressor-apb42faamt-r290-400v-3ph-42-cm3) (H+H Kältetechnik, Tyskland), artikel 122-APB42FAAMT, webbutik, privatköpare OK, "2–5 arbetsdagar"; stängt över helgerna, beställningar hanteras från 11 jan. Lager och stutsmått inte bekräftade. Andra källa: [Hawco (UK)](https://www.hawco.co.uk/refrigeration/service-components/compressors/42cc-r290-3-phase-inverter-scroll-compressor-10-sc-apb42faamt), £476 exkl. moms, men inget svar på förfrågan, erbjudandet på €400 gäller "till tillverkare", och sidan säger att en F-gastekniker måste installera den. Reservmodell om APB42 inte går att få: APB52FFAMT (€799 exkl. moms, samma tyska butik), inte vald |
| Monteringsbultar | 4 × sexkantsbult, 8.8 förzinkad eller A2, + 8 stora brickor + 4 låsmuttrar. **Storleken obekräftad** (databladet anger inget hålmått): mät hylsans hål när kompressorn kommer, M8 för ≈ 9 mm, M10 för ≈ 11 mm; längd = bottenplatta + hylsa + mutter + 5 mm (≈ 60–80 mm). Kläm bara hylsan så att gummit kan röra sig | – | – | 4 | ≈ 50–100 kr | 🔎 valfri järnhandel (Biltema, Clas Ohlson, Hornbach) |
| Gummifötter | SCI:s datablad: 4 gummifötter **SC31D009H01** följer med kompressorn (monteringssats SC01D525); 4 distanshylsor **SC10D377H01** är tillval, be om dem med beställningen | – | – | 4 + 4 hylsor | 0 kr (hylsor ≈ 0–200 kr om de kostar extra) | ❓ bekräfta med säljaren att fötter och hylsor ligger i lådan |
| Kompressorolja (reserv) | PZ46M (POE), fyllningen på 0,9 L finns redan i kompressorn | – | – | 0–1 | ≈ 300 kr | ❓ kompressorsäljaren |

## 2. Köldmediekrets (modul 1, inne i den täta lådan)

| Del | Artikelnummer | Anslutningar | Tryckklass | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| Kondensor, Micro Plate, 30 plattor, godkänd för R290 | Danfoss **H62L-CZ-30**, **111B8363** | Köldmedium: 5/8" hetgas in, 1/4" vätska ut (lödning). Vatten: G1¼ | 49 bar på köldmediesidan | 1 | Inte offentligt (≈ 2 500–4 500 kr) | ✅ [Danfoss butik](https://store.danfoss.com/en/p/111B8363) (inget pris visas, beställ via en Danfoss-grossist: Kruff, Frigopartners, Refrico) |
| Förångare, Micro Plate, 36 plattor | Danfoss **H39L-EZU-36**, **111B8655** | Köldmedium: 8,2 mm (≈ 5/16") vätska in, 5/8" suggas ut (lödning). Köldbärare: G1 | PS ≥ 30 bar(g) (kontrollera databladet) | 1 | Inte offentligt (≈ 2 000–4 000 kr) | ✅ [Danfoss butik Sverige](https://store.danfoss.com/se/en/p/111B8655) (inget pris visas, beställ via grossist) |
| Elektronisk expansionsventil, säte 2,0 mm, Kv 0,16 | Sanhua **DPF(T01)2.0C**, 10130392402 (eller L-versionen 10130409402). **Beställ R290-versionen** och be om dess PED/CE-försäkran | 1/4" (6,35 mm) lödning | MOP 49 bar | 1 | ≈ 500–900 kr | 🔎 [BRGroup, Sanhuas EEV-sortiment](https://e-brgroup.eu/en/1056-electronic-expansion-valves) (Litauen; listar DPF 1.8C och 2.2C, fråga efter 2.0C) eller Sanhua Europe (info@sanhuaeurope.com) |
| EEV-spole, 12 V unipolär | Sanhua **PQ-M10012-004002** | Spolens egen kabel | – | 1 | ≈ 200–400 kr | 🔎 samma som ventilen, säljs oftast som sats |
| Torkfilter, solid kärna, liten storlek (ändrat 24 dec 2026 från DML 083s, sparar cirka 30 g propan) | Danfoss **DML 033s**, 023Z4555 (listat som 32-pack; be grossisten om ett exemplar) | 3/8" lödning, samma som förut | 46 bar, godkänt för R290 (14,6 kW) | 1 | Pris efter inloggning (≈ 200–350 kr) | ✅ [Danfoss butik](https://store.danfoss.com/en/p/023Z4555) (inget pris visas, beställ via en grossist) |
| Synglas med fuktindikator | Danfoss **SGP 10s** (välj den R290-godkända varianten, t.ex. 014L0190 eller 014L0035, bekräfta med grossisten) | 10 mm / 3/8" lödning | Kontrollera databladet (≥ 30 bar) | 1 | ≈ 300–500 kr | 🔎 [Danfoss butik, SGP 10s N](https://store.danfoss.com/en/Climate-Solutions/Climate-Solutions-for-cooling/Sight-glasses/Sight-glasses/SG-SGP/SGP-10s-N%2C-Sight-glass%2C-Solder%2C-ODF%2C-10-mm%2C-Solder%2C-ODF%2C-10-00-mm/p/014L0190) |
| HP-pressostat, tät, manuell återställning, ~27 bar(g) | Danfoss patronserie **ACB** (kod återstår att välja) | 7/16" UNF eller kapillär/lödd (undvik flare inne i lådan) | Klassad för R290, ≥ 30 bar | 1 | ≈ 500–1 000 kr | 🔎 [Danfoss ACB-sortiment](https://designcenter.danfoss.com/products/climate-solutions-for-cooling/switches/cartridge-pressure-switches/acb---ccb/p/061F7959) — välj kod med grossisten |
| LP-pressostat, tät, automatisk återställning, 1,5 bar(g) | Danfoss patronserie **ACB** (kod återstår att välja) | Som ovan | Som ovan | 1 | ≈ 500–1 000 kr | 🔎 samma som HP-pressostaten |
| Hetgastermostat, 120 °C, tät bimetall, klämmontage | Sensata/Klixon hermetisk skivtyp (välj) | Klämma, inom 150 mm från kompressorns utlopp | – | 1 | ≈ 200–400 kr | ❓ Refrico, Kruff eller Elfa |
| Tryckgivare för sugtryck, HC-version (kolväte) | Sanhua **YCQB02H01** (2 m kabel) eller **YCQB02H18** (4,9 m kabel), 0–20 bar, 0,5–3,5 V | 7/16" UNF / 1/4" flare, på en schraderventil | – | 1 | ≈ 300–600 kr | 🔎 BRGroup / Sanhuas EU-återförsäljare |
| Tryckgivare för hetgastryck | Sanhua **YCQB04H50**, 0–34,5 bar, 0,5–4,5 V | Som ovan | – | 1 | ≈ 300–600 kr | 🔎 BRGroup / Sanhuas EU-återförsäljare |
| NTC för suggas | Sanhua **NTC2A1** (eller vad SEC611-manualen anger) | Klämma | – | 1 | ≈ 100–200 kr | 🔎 med ventilsatsen |
| Temperaturgivare för hetgas | Högtemperatur-NTC eller PT1000, till 150 °C | Klämma | – | 1 | ≈ 100–300 kr | ❓ Elfa / Refrico |
| Vibrationsdämpare | Flätat rostfritt, kopparändar: 5/8" sug och 3/8" hetgas (Danfoss VIBSORBER eller Castel 4220, välj) | ODF-lödning | ≥ 30 bar(g), R290 | 2 | ≈ 400–800 kr styck | ❓ Kruff, Frigopartners, Refrico |
| Schraderventiler för service, lödda, med lock | Valfri R290-klassad serviceventil, 1/4" | Lödning | ≥ 45 bar | 3–4 | ≈ 50–100 kr styck | ❓ kylgrossist |
| Kopparrör, EN 12735-1 | 5/8" × 1.0, 3/8" × 0.8, 5/16" × 0.8, 1/4" × 0.8 mm | – | – | ≈ 2 m av varje | ≈ 600–1 000 kr totalt | ❓ kylgrossist |
| Kopparförminskningar (lödda, kylkvalitet) | 5/8"→3/8", 1/4"→5/16", 5/16"→3/8", och 1/4"-adaptrar vid expansionsventilen och förångarens inlopp; kontrollera mot varje dels stutsmått före beställning | Lödda | – | ≈ 6 | ≈ 200–400 kr | ❓ kylgrossist |
| Silverlod | 15 % Ag (Cu–Cu), **≥ 45 % Ag** + flussmedel för plattvärmeväxlarna (Danfoss begär minst 45 %) och mässing/stål | – | – | 1 sats | ≈ 400–800 kr | ❓ kylgrossist |
| Köldmedium R290, kylkvalitet | Liten återfyllningsbar flaska (aldrig campinggasol). Fyllning cirka 210–430 g, högst 400 g | – | – | 1 | ≈ 1 000–2 000 kr | ❓ Kylma, Refrico |
| **Tillval:** sug-/vätskevärmeväxlare (IHX) med förbikoppling | SWEP **B5THx** med få plattor (t.ex. B5THx14), välj | 3/4" + 1/2" lödning (varierar) | 45 bar (R290 anges inte på butikssidan) | 0–1 | Pris efter inloggning | 🔎 [Schiessl B5THx14](https://www.schiessl-kaelte.com/en_DE/Shop/Evaporators-condensers/Plate-heat-exchangers/Soldered/SWEP-plate-heat-exchanger-45bar-B5THx14-1P-SC-M-4x3-4-amp-16solder~p25778). **Rekommenderas inte**: hetgasen går till 128–136 °C vid W55 / varmvatten, över gränsen 120 °C |

## 3. Hydronik (modul 2, ovanpå lådan)

| Del | Artikelnummer | Anslutningar | Tryckklass | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| Köldbärarpump: **återanvänd den gamla värmepumpens köldbärarpump** (valt 24 dec; utbytt för ett par år sedan, alltså ganska ny) | Modellen läses av på märkskylten | G1½ (kontrollera) | – | 1 | 0 kr (återanvänd) | Foto på märkskylten behövs fortfarande för att kontrollera flöde/tryck (≥ 1,9 m³/h vid ~5–7 m) och hur varvtalet styrs (PWM, 0–10 V eller fasta steg) |
| Bara reservalternativ, om den gamla köldbärarpumpen någon gång går sönder (köps inte nu) | Wilo **Varios PICO-STG 25/1-8 180**, ZB00062489, iPWM GT-läge, + iPWM-signalkabel 4193901 | G1½ utvändig, 180 mm | PN10; vätska −20…+95 °C (GT), vatten-glykol ≤ 50 %; max 8,4 m / 4,4 m³/h | 0 | **≈ 3 500 kr levererad från Pumpa.eu** (€258,17 inkl. moms, sidan säger inte vilket lands; + PWM-kabel ≈ €15 + frakt ≈ €20–40, visas inte på sidan) eller **≈ 4 400 kr från Elettronew** (€339,28 inkl. moms + kabel + frakt, visas inte). Vid ≈ 11,5 kr/€; momsen kan justeras till svenska 25 % i kassan | ✅ [Pumpa.eu](https://pumpa.eu/en/wilo-varios-pico-stg); även ✅ [Elettronew, art. 4232743, €339,28 inkl. moms + frakt, skickar till Sverige](https://www.elettronew.com/en/pumps-wilo/wilo-varios-pico-stg-25-1-8-180-4232743-wet-rotor-recirculation-pump-30665.html) (kabel 4193901 tillkommer). **Etanol:** fungerar bra i praktiken (den är tunnare än glykol); Wilo nämner bara glykol, så ett garantianspråk kan nekas. Kondens vid −8 °C köldbärare: sätt på ett isolerskal, håll elektronikhuvudet torrt |
| Andra reservalternativet | Grundfos **UPM GEO 25-85 180** (59C23853; NIBE reservdel 524411), gjord för kall köldbärare | G1½ utvändig, 180 mm | PN10 | 0 | £492 (≈ 6 500 kr) | ✅ [JS Energi](https://jsenergi.co.uk/nibe-spare-parts/nibe-berg-och-jordvarme/nibe-f1245-6-cu-065075/035-cirkulationspump-grundfos-upmgeo-25-85-180mm.html). Kontrollerat 24 dec: ingen billigare köldklassad kinesisk pump hittad (Shimge APM min +2 °C; inga köldata från Shinhoo) |
| Reservalternativ, andra tillverkare (26 dec 2026; köps inte nu) | Wilo **Yonos PARA GT 25/7.5 PWM1**, 180 mm (inte RKC-versionen, som saknar PWM-ingång) | G1½, 180 mm | Vätska −20…+95 °C, vatten-glykol upp till 1:1; max 7,6 m, 4 m³/h; KTL-belagt pumphus mot kondens (Wilo Cooling-Shell för kyldrift). Etanol: fungerar bra i praktiken; Wilo nämner bara glykol, så garantin kan nekas | 0 | OEM-del, inget svenskt butikspris hittat; begagnade på eBay.de, nya från reservdelsbutiker för värmepumpar (≈ 2 000–3 500 kr, uppskattning) | ✅ [Wilos datablad (Viessmann community)](https://community.viessmann.de/viessmann/attachments/viessmann/customers-heatpump-hybrid/16848/1/Wilo%20Yonos%20Para%20GT.pdf) |
| Reservalternativ, andra tillverkare (köps inte nu) | Wilo **Stratos PARA 25/1-8** (PWM eller 0–10 V beroende på version) | G1½, 180 mm | Vätska bara från −10 °C: för varm gräns för köldbärare på −8 °C med marginal | 0 | OEM-del, pris inte hittat | 🔎 datablad på loebbeshop.de (inte kontrollerat här) |
| Billigaste vägen | En PWM-köldbärarpump från en skrotad värmepump (NIBE, CTC, IVT och Thermia använder alla Grundfos UPM GEO/UPML GEO eller Wilo Para/Yonos PARA GT som köldbärarpumpar) | – | Kontrollera att märkskylten säger GEO/GT eller köldbärare/−10 °C eller kallare | 0 | ≈ 0–500 kr begagnad | 🔎 Blocket "bergvärmepump defekt" |
| Värmebärarpump, PWM in + återkoppling ut (inte för köldbärare) | Grundfos **ALPHA2 GO 25-75 180** | G1½ utvändig, 180 mm | PN10 | 1 | ≈ 3 000–3 800 kr | 🔎 [Prisjakt-sökning](https://www.prisjakt.nu/search?search=alpha2%20go%2025-75%20180), 🔎 [Lemu.dk](https://www.lemu.dk/en/product/alpha2-go-25-75-180-id-380475275) |
| PWM-signalkabel till ALPHA2 GO, 2 m | Grundfos **99165309** (Mini Superseal) | Kontakt | – | 1 | €15,10 (≈ 175 kr) | ✅ [Pumpa.eu](https://pumpa.eu/en/grundfos-mini-superseal-signal-cable) |
| Växelventil för varmvatten, 3-vägs med 24 V-motor — **vald 26 dec 2026** i stället för ESBE VRG131 + ARA643 | **Tonhe T25-B3-serien, 3-vägs motorkulventil, DN25 (1" BSP), L-borrad, 24 V DC** (t.ex. A150-T25-S3-B), 3-tråds CR02-typ; om den erbjuds, beställ versionen "with feedback" (5–7 trådar, ändlägesbrytare till DI6/DI7) | 1" BSP | PN10, medium 0–95 °C, IP67, ≤ 0,5 A, 5 s gångtid | 1 | ≈ €60–90 levererad (≈ 600–1 100 kr; styckpriset inte bekräftat än) | 🔎 [Tonhe (Kina), butik](https://tonhe.en.alibaba.com/product/60740516730-802949883/A150_T25_S3_B_3_way_1_inch_DN25_L_T_type_motorized_valve_with_manual_override.html), [datablad](https://pdf.directindustry.com/pdf/taizhou-tonhe-flow-control-equipment-co-ltd/tonhe-t15-25-series-3-way-motorized-valve-hvac-water-heating/68093-514771.html); samma typ säljs på AliExpress/Fruugo |
| 3-vägs förbikopplingsventil för utedelen + 24 V-ställdon | ESBE VRG131 DN25 + ARA643, **förblir ESBE**: de billiga motorkulventilerna är klassade för 0–95 °C och köldbäraren når −8 °C; ESBE-huset är klassat under 0 °C. Montera ställdonet ovanför ventilen, borta från droppande kondens | Rp 1 | PN10 | 1 | ≈ 3 050 kr | ✅ [Hornbach, art 5112126](https://www.hornbach.se/p/shuntventil-esbe-3-vag-g25-vrg131-dn25-4905438/5112126/); [Bola Systems ARA643](https://www.bolasystems.com/esbe-ara643-actuator-24-v-12100100) |
| Luft-/smutsavskiljare (mikrobubblor), avluftningen dragen in i lådan | DN25, valfritt märke (t.ex. Spirotech, Flamco) | Rp 1 / press | PN6+ | 2 | ≈ 800–1 500 kr styck | 🔎 [Prisjakt-sökning](https://www.prisjakt.nu/search?search=mikrobubbelavskiljare) |
| Smutsfilter, 0,5 mm maska, före varje plattvärmeväxlare | DN25 | Rp 1 | PN10 | 2 | ≈ 150–300 kr styck | 🔎 [Prisjakt-sökning](https://www.prisjakt.nu/search?search=smutsfilter%20dn25) |
| Säkerhetsventiler | Köldbärare 3 bar, värme 2,5–3 bar; utloppet draget **ut i det fria eller in i propanlådan** (en läcka i en växlare kan föra propan ut i vattnet), inte till golvbrunn | R½–R¾ | – | 2 | ≈ 150–300 kr styck | 🔎 [Prisjakt-sökning](https://www.prisjakt.nu/search?search=s%C3%A4kerhetsventil%20v%C3%A4rme) |
| Avstängningskulventiler + avtappningar | DN25, på båda sidor om varje plattvärmeväxlare och utedelen | Rp 1 | PN10+ | ≈ 8 | ≈ 100–200 kr styck | 🔎 VVS-webbutik / Prisjakt |
| Flexibla slangar och unionskopplingar till plattvärmeväxlarna | DN25 korrugerad rostfri med isolering | G1 / G1¼ unionskopplingar | PN10 | ≈ 4 | ≈ 200–400 kr styck | 🔎 VVS-webbutik / Prisjakt |
| Expansionskärl, köldbärare | Befintligt, återanvänds, sitter kvar på väggen | – | – | 0 | 0 kr | – |
| Expansionskärl, värmekretsen, **≈ 80 L** (ackumulatortanken ger mer vatten: uppvärmt från 10 till 90 °C ökar 700 L med cirka 25 L, vilket kräver cirka 70 L kärl, plus det radiatorerna behöver i dag). Återanvänd det befintliga bara om det är minst så stort, eller sätt det här bredvid | Valfritt expansionskärl för värme 80 L, 3 bar, förtryck = statisk höjd + 0,3 bar | R¾–R1 | 3 bar (≥ 6 bar kärl) | 1 | ≈ 1 000–2 000 kr (uppskattning) | 🔎 [Prisjakt "expansionskärl 80 liter"](https://www.prisjakt.nu/search?search=expansionsk%C3%A4rl%2080%20liter) / VVS-webbutik |
| Temperaturgivare för köldbärare/vatten (+1 inne i elskåpet, +1 i tanken i slingans höjd) | DS18B20 vattentät + dykfickor | Dykficka | – | 10 | ≈ 250–450 kr totalt | 🔎 Kjell & Company, AliExpress |
| Isolering | Slutna celler (typ Armaflex) för köldbärarrör | – | – | – | ≈ 300–600 kr | 🔎 VVS-webbutik / Prisjakt |
| Skottkopplingar i lådans tak för vatten- och köldbärarrören, och för avluftningsreturerna | 4 × G1 skottkoppling (genomföring) + 2 × G½ för avluftnings-/avtappningsreturerna in i lådan | G1 / G½ | PN10 | 6 | ≈ 300–600 kr | 🔎 VVS-webbutik / Prisjakt |
| Adaptrar på kondensorns vattensida | G1¼ → G1 förminskningsnipplar/unionskopplingar | G1¼ / G1 | PN10 | 2 | ≈ 100–200 kr | 🔎 VVS-webbutik |
| Rör till ackumulatortanken | 28 mm koppar (eller PEX 25), 3 rör × ≈ 3,5 m, + kopplingar, + 20 mm cellgummiisolering | Press / klämring | PN10 | ≈ 11 m | ≈ 1 300–2 000 kr | 🔎 VVS-webbutik / Prisjakt |
| Manometrar, påfyllningsventiler, manuella avluftare | Manometer 0–4 bar på köldbärare och värme, 2 påfyllningsventiler, 3–4 manuella avluftare | ½" / ⅜" | – | 1 sats | ≈ 300–600 kr | 🔎 VVS-webbutik / Prisjakt |
| Etanol för påfyllning av köldbäraren | Köldbäraretanol (denaturerad, för bergvärme), ≈ 5 L, för att återställa 28–30 % när den nya kretsen är fylld | – | – | ≈ 5 L | ≈ 200–400 kr | 🔎 VVS-webbutik / Biltema |
| Klämtermometer för rör, för underkylning vid första start | Verktyg (konstruktionen har ingen fast givare på vätskeledningen): låna, räknas inte | Klämma | – | 1 | 0 kr (verktyg) | – |
| **Frikylans gren, förberedd nu** (valt 26 dec 2026, [frikyla.md](frikyla.md)) | 2 T-rör, 3 kulventiler med långa spakhalsar (för isoleringen), 2 proppar | DN25 | PN10, mässing eller rostfritt, för köldbärare på −8 °C | 1 sats | ≈ 500–800 kr | 🔎 VVS-webbutik / Prisjakt |

### Frikylasats (tillval, läggs till när det önskas, inte med i totalsumman)

Kyler en fläktkonvektor på övervåningen med kall köldbärare på sommaren (se [frikyla.md](frikyla.md)). Bara grenen ovan köps nu.

| Del | Krav | Pris |
|---|---|---|
| Lödd plattvärmeväxlare | ≈ 1 m², 30–40 plattor, 1" anslutningar, ≤ 10–15 kPa vid 1,9 m³/h, godkänd för ≥ 6 bar (inte typen Wiltec/Hrale, bara 0,5 bar i Europa) | ≈ 1 500–2 500 kr |
| Kretsens pump | 0,6 m³/h vid 5 m, klassad för kallt vatten | 0–500 kr begagnad, ≈ 1 700–3 500 kr ny |
| Expansionskärl 8 L, säkerhetsventil 3 bar, manometer, påfyllningsventil, avluftare | | ≈ 600–1 000 kr |
| Rör ≈ 2 × 10 m och kopplingar | 22 mm koppar eller PEX 25 | ≈ 1 000–1 500 kr |
| Cellgummiisolering 13–19 mm, avloppsrör | | ≈ 600–1 000 kr |
| Propylenglykol, ≈ 3 L koncentrat | | ≈ 200–300 kr |
| Relä K4, 2 givare, kabel W28 | | ≈ 300–400 kr |
| Fläktkonvektor för kyla | ≥ 3,5 kW kyla vid 7/12 °C på medelhög hastighet, 2-rörs, ≤ 30 kPa, dropptråg och avlopp; måste godta vatten upp till ≈ 16 °C | ≈ 1 500–3 000 kr begagnad (Blocket "fläktkonvektor kyla", "fancoil", "kylkonvektor"), ≈ 7 000–15 000 kr ny |
| **Satsen totalt** | | **≈ 6 000–10 000 kr med begagnad fläktkonvektor** |

## 4. Ackumulatortank med tappvattenväxlare (modul 3)

| Del | Artikelnummer | Anslutningar | Tryckklass | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| **Ackumulatortank fylld med radiatorvatten, med en inbyggd värmeväxlare som gör tappvarmvattnet** (tappvattenslinga eller tank-i-tank), **500–700 L** (vanligaste storleken). Rättat 26 dec 2026: det är inte en tappvattentank med värmeslinga. Värmepumpen och elpatronen värmer tankens vatten; radiatorerna/golvvärmen och tappvattnet hämtar båda sin värme därifrån. **Klassad för minst 90 °C** (solöverskott värmer den till 75–80 °C); många tankar är bara klassade för 85 °C (t.ex. NIBE UKV 500, Haato HUKV), så kontrollera märkskylten. **Isoleringen måste gå att ta av** (mjuk eller avtagbar), annars går den inte genom dörrarna | Köps begagnad, valfritt fabrikat | Värmeanslutningar G1–G1¼; tappvattenslinga G¾–G1 (kontrollera) | Värmesidan ≥ 3 bar (säkerhetsventil 2,5–3 bar); tappvattenväxlaren 9–10 bar (9 bar-ventil på kallvattnet in) | 1 | ≈ 0–3 000 kr | 🔎 [Blocket "ackumulatortank"](https://www.blocket.se/annonser/hela_sverige?q=ackumulatortank), sök även "ackumulatortank tappvattenslinga", "ackumulatortank med solslinga", "VVX-tank" / "tank-i-tank" |
| Elpatron 3 × 2 kW (reserv och solöverskott) med en termostat som går upp till 75–80 °C och ett överhettningsskydd med manuell återställning (≈ 90 °C), helst ett som själv bryter strömmen till elementen | Passar tankens muff | Tankmuff | – | 1 | ≈ 800–1 500 kr | 🔎 [Prisjakt-sökning](https://www.prisjakt.nu/search?search=elpatron%206kW) |
| Termostatisk blandningsventil på varmvattnet ut, ställd på 55–58 °C (skållningsskydd; tanken går på 75–80 °C) | ESBE **VTA 322 / VTA 522**, 35–60 °C | DN20 | – | 1 | ≈ 500–1 000 kr | 🔎 [Prisjakt](https://www.prisjakt.nu/search?search=esbe%20vta) / VVS-webbutik |
| Backventil i värmepumpens retur från tanken (hindrar varmt tankvatten från att rinna baklänges genom värmepumpen) | Valfri DN25 mässing | DN25 | PN10 | 1 | ≈ 100–200 kr | 🔎 VVS-webbutik |
| Säkerhetsventil för tappvatten, 9 bar, på kallvattnet in till tankens tappvattenväxlare | Valfri säkerhetsventil 9 bar | R¾ | 9 bar | 1 | ≈ 200–400 kr | 🔎 VVS-webbutik |
| **Radiatorshunt vid tanken**: 3-vägs blandningsventil + 24 V 3-punktsställdon | **Återanvänd den gamla värmepumpens shunt för Kurva 2** om den tar ett 24 V-ställdon (byt en 230 V-motor mot en på 24 V); annars ESBE **VRG131 DN25** + **ARA643** | Rp 1 | PN10 | 1 | 0–3 000 kr (räknas som ≈ 1 500 tills den gamla värmepumpens shunt är kontrollerad) | ✅ ventil och ställdon som i avsnitt 3 |
| **Radiatorpump vid tanken** | **Återanvänd den gamla värmepumpens värmebärarpump** (eller en från en gammal värmepump); annars Grundfos ALPHA2 GO / UPM3 25-60 | G1½, 180 mm | PN10 | 1 | 0–2 500 kr (räknas som ≈ 1 250 tills det är kontrollerat) | 🔎 VVS-webbutik / Prisjakt |
| Tillval: temperaturstyrd säkerhetsventil på värmesidan (inte inräknad) | 90–95 °C / 3 bar | R¾ | – | 0–1 | ≈ 300–600 kr | 🔎 VVS-webbutik |

**Vanliga storlekar, att jämföra med takhöjden och dörrarna.** Från tillverkarnas datablad; begagnade tankar varierar:

| Storlek | Diameter utan isolering | Diameter med isolering | Höjd | Resningshöjd (min uppskattning: √(höjd² + diameter²), utan isolering) | Dörr som krävs (utan isolering) |
|---|---|---|---|---|---|
| 500 L | ≈ 650–660 mm | ≈ 750–860 mm | ≈ 1,62–1,84 m | ≈ 1,75–1,95 m | 8M-dörr (≈ 72 cm fritt) |
| 700–750 L | ≈ 750 mm | ≈ 950 mm | ≈ 1,95–2,03 m | **≈ 2,05–2,15 m**: trångt under 2,2 m i tak | 9M-dörr (≈ 82 cm fritt) |

Källor: [Laddotank ECO COMBI 500](https://cdn.abicart.com/shop/29690/art59/199629759-0ef28d-Laddotank_Catalogue_2019.1_SE.indd.pdf) (Ø650 utan, Ø750 med isolering, H 1 619 mm, tank 3 bar, slinga 6 bar, 99 °C), [NIBE UKV 500](https://www.bygghemma.se/hus-och-bygg/varme-och-ventilation/tankar-och-vattenberedare/ackumulatortank/ackumulatortank-nibe-ukv-500/p-2007542) (Ø662 utan, Ø860 × 1 835 mm med isolering, 85 °C), [Haato HUKV 750](https://www.onninen.fi/en/haato-varaaja-haato-haato-hukv-750-puskurisailio/p/CLB284) (Ø750 utan, Ø950 med isolering, H 2 026 mm, 85 °C). **Mät resningshöjden på tanken du hittar** (tanken på sidan, hörn till hörn) och dörrarnas fria bredd på vägen in. Observera att Laddotankens tappvattenslinga bara är klassad för 6 bar: tappvattensidan behöver 9–10 bar.

**Rader som beror på tanktypen (26 dec 2026, avgörs tillsammans med elplanen, som arbetar om ventiler och anslutningar):**
- **Säkerhetsventiler:** tanken är en del av värmekretsen, så den befintliga säkerhetsventilen för värme (2,5–3 bar) skyddar den. Tappvattenväxlaren behöver en egen säkerhetsventil på 9–10 bar på kallvattnet in; 9 bar-ventilen i den gamla tankraden hör hemma där, inte på tanken.
- **Blandningsventil:** behövs fortfarande. Tappvattnet från växlaren kan vara nästan lika varmt som tanken (75–80 °C med solöverskott).
- **Expansionsvolym:** se raden om expansionskärl i avsnitt 3 (dimensionerat för 700 L).
- **Elpatron:** fungerar bra i tanken (radiatorvatten); den måste passa muffen på tanken du hittar.
- **Backventilen i "tankslingans retur" och 3-vägsventilen för varmvatten:** dessa ritades för den gamla tanktypen; vänta på elplanen innan de ändras.

### Poolvärme 

Poolens värmeväxlare finns redan. De här delarna låter värmepumpen skicka värme till den.

| Del | Artikelnummer | Anslutningar | Klassning | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| 3-vägs växelventil för poolen med 24 V-motor | Samma Tonhe 24 V DN25 L-borrad motorkulventil som varmvattenventilen (vald 26 dec 2026) | 1" BSP | PN10, 0–95 °C | 1 | ≈ 600–1 100 kr | 🔎 som varmvattenventilen |
| Flödesvakt på växlarens poolsida (bekräftar att filterpumpen går) | Paddeltyp, valfritt märke, 24 V-kontakt | G1 | – | 1 | ≈ 300–700 kr | 🔎 VVS-/poolwebbutik |
| 2 extra DS18B20-givare med dykfickor (poolvatten in, växlarens primärretur) | – | Dykficka | – | 2 | ≈ 100–200 kr | 🔎 Kjell / Elfa |
| Kablar W24 (ventilens ställdon, 4G0.75) och W25 (flödesvakt, 2×0.75), skärmade | – | – | – | på plats | räknas i W01–W31 | 🔎 Elektroimportören / Elfa |

## 5 + 6. Elskåp (modul 4, ett stålskåp, 400 V-halva och 24 V-halva)

Ändrat 22 dec 2026: ett skåp i stället för två. Cirka 600 B × 800 H × 250 D mm (satt i 3D-modellen 24 dec; 800 brett får inte plats mellan tank och värmepump), en jordad mellanvägg av stål mellan 400 V-halvan (cirka 332 mm bred inuti) och 24 V-halvan (cirka 262 mm), omriktarens kylflänsar genom bakväggen, ingen fläkt inuti. Layout och koppling finns i `electrical-wiring-plan.md`.

**Kontroll att allt ryms på 600 mm bredd.** Coolvert frame 2 är cirka 165 mm bred, så den ryms i halvan på 332 mm. DIN-delarna för 400 V (jordfelsbrytare typ B och typ A, 4 moduler var, två 3-poliga dvärgbrytare, personskyddsbrytare, energimätare 4 moduler) blir tillsammans cirka 20 moduler ≈ 360 mm. Det är mer än en skena på 332 mm, så använd två skenor för dem (höjden 800 mm ger plats för tre skenor plus omriktaren). K1, K2, KF, plintar och jordskenan ryms på den nedersta skenan. I 24 V-halvan blir det trångt på 262 mm med SEC611 (87 mm) och NORVI sida vid sida. Sätt dem på varsin rad om NORVI-modellen du väljer är bredare än cirka 160 mm. Nätaggregat, transformator, omvandlare, säkringar och KR (≈ 190 mm) ryms på en skena.

### Själva skåpet

| Del | Artikelnummer | Anslutningar | Klassning | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| Stålskåp med montageplåt, ~600 B × 800 H × 250 D | **Rittal AX 1058.000** (600 × 800 × 250, med montageplåt) | – | IP55–66 | 1 | €197 inkl. tysk moms + frakt (≈ 2 400–2 900 kr) | ✅ [Elektromax24](https://elektromax24.de/rittal-kompakt-schaltschrank-1tuerig-600x800x250mm) (DE). Alternativ i Sverige: Eaton CS 600×800×250 hos RS, 4 592 kr |
| Mellanvägg, 1,5–2 mm förzinkad stålplåt bockad till ett L, skruvad i montageplåten, 1 genomföring | Tillkapad efter mått | – | Jordad | 1 | ≈ 100–300 kr | 🔎 lokal plåtslagare / Biltema |
| Flänsplåtar i botten, en per halva, + förskruvningar till ~16 kablar (inkl. 1 EMC M20 för motorkabeln) | Lapp SKINTOP | – | IP66+ | 1 sats | ≈ 700–1 400 kr | 🔎 Elfa / Automationsdirekt |
| Kylflänsfläkt på omriktarens flänsar (utanför skåpet), 120 mm, 24 V DC, fingerskydd | ebm-papst 4414 F / Sunon | – | – | 1 | ≈ 150–350 kr | 🔎 Elfa / Kjell |
| DIN-skena, plintar, ändhylsor, kabelrännor, märkning | Phoenix / Wago | – | – | 1 sats | ≈ 500–900 kr | 🔎 Automationsdirekt |
| Kablar W01–W31 (se elplanen; W29 = H07RN-F 3G1.5, 10 m till utedelens fläkt): W20 är nu fyra skärmade CAT6 F/UTP 1-wire-slingor (4 + 5 + 15 + 10 m), W23 en skärmad 3×2×0.5 med 3 par, 5 m | – | – | – | ≈ 80 m | ≈ 2 700–4 300 kr | 🔎 Elektroimportören / Elfa |
| Jordskena, jordflätor, kabelskor, tandade brickor | – | – | – | 1 sats | ≈ 300–500 kr | 🔎 Elektroimportören / Biltema |

### 400 V-halvan

| Del | Artikelnummer | Anslutningar | Klassning | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| Kompressorns omriktare, 400 V 3-fas, 5,5 kW / 14 A, frame 2, version med kylfläns (genom väggen) | Invertek **Optidrive Coolvert CV-240140-3FHE** (CV-2-4-0140-3-F-H-E) | Plintar | STO SIL3, baksida IP55 | 1 | ≈ 6 500–8 000 kr (en serbisk återförsäljare listar tvillingen med kylplatta CV-240140-3FCE för 52 587 RSD ≈ €450 exkl. moms) | 🔎 [ASB Drives Coolvert-sortiment](https://www.asb-drives.eu/equipment/freq/id/coolvert/) (DE, modellen listad, pris på förfrågan) |
| Huvudbrytare Q0, 4-polig 25 A, dörrkopplad med låsbart vred | ABB OT25 + dörrvredssats, eller Schneider VCF | – | – | 1 | ≈ 400–800 kr | 🔎 Elektroimportören / Automationsdirekt |
| Jordfelsbrytare på kompressorgruppen: **vänta, behövs troligen inte** (elplanen säger att en fast maskin på egen grupp inte behöver någon) | Om en någon gång behövs: typ B, 4-polig, ≥ 25 A, **300 mA tidsfördröjd (S)**. Inte 30 mA: omriktaren läcker > 3,5 mA och löser ut den. Chint NL210 40 A 30 mA som hittades tidigare har fel märkdata | DIN | 300 mA S | 0–1 | 0 kr (≈ 1 700–2 500 kr om den behövs) | ❓ typ B 300 mA S: fråga butiker för elbilsladdare (t.ex. [Energibutiken](https://www.energibutiken.se/en/jordfelsbrytare-typ-b/445-jordfelsbrytare-typ-b-40a-30ma-3p-4-pol.html)) om 300 mA-versionen |
| Jordfelsbrytare typ A 30 mA + dvärgbrytare (3p C16, 3p C10) + personskyddsbrytare 1p+N C10 | Schneider / ABB / Hager | DIN | – | 1 sats | ≈ 900–1 500 kr | 🔎 Elektroimportören / Automationsdirekt |
| K1 kontaktor, AC-3 9 A, spole 24 V DC, + **frontblock med 2 NO hjälpkontakter** (K1 behöver 3 NO hjälpkontakter totalt) | ABB AF09 + CA4-20 / Schneider LC1D09BD + LADN20 | DIN | – | 1 | ≈ 400–700 kr | 🔎 Automationsdirekt |
| K2a–K2c modulkontaktorer, en per 2 kW-steg i elpatronen (ersätter den enda K2; solöverskott), 2-poliga AC-1 20–25 A, spole 24 V AC/DC | ABB **ESB20-20N-01** / Hager **ESC225**-typ | DIN | – | 3 | ≈ 900–1 500 kr totalt | 🔎 Automationsdirekt |
| Fläktkontaktor KF, spole 24 V DC, **4-polig med brytande huvudpoler** (fläkten går när KF är strömlös, elplanens krets C), AC-3-klassad för fläkten | Schneider **LC1D098BD** (2 NO + 2 NC huvudpoler) eller likvärdig | DIN | – | 1 | ≈ 700–1 100 kr | 🔎 Automationsdirekt / Elfa |
| Energimätare, 3-fas Modbus (tillval, för verklig COP) | Eastron **SDM630-Modbus** | DIN | – | 0–1 (tillval, inte med i totalsumman) | ≈ 900–1 300 kr | 🔎 [Prisjakt-sökning](https://www.prisjakt.nu/search?search=SDM630%20modbus) |

### 24 V-halvan

| Del | Artikelnummer | Anslutningar | Klassning | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| Överhettningsregulator till EEV, Modbus RS485 | Sanhua **SEC611-R6**, 10680005102 (R6 = Modbus; R4 saknar det) | DIN-skena, 24 V AC/DC ≥ 15 VA | Godkänd för R290 | 1 | ≈ 1 000–2 000 kr | 🔎 [BRGroup listar SEC611-R4](https://e-brgroup.eu/en/automation/3862-eev-controller-5-pin-sec611-r4-05-35v-10680001002.html): be dem om **R6**. Undvik eBay-säljare från Kina (förfalskningar, gammal firmware) |
| Superkondensatormodul (stänger EEV vid strömavbrott) | Sanhua **SP02**, 10680004702 (bekräfta med återförsäljaren) | Kopplas till SEC611 | – | 1 | ≈ 400–800 kr | ❓ BRGroup / Sanhua Europe |
| Överordnad styrning, ESP32: 8 DI, 6 reläer, 2 transistorutgångar, RS485 | **NORVI IIOT AE01-R** | DIN | 24 V | 1 | ≈ 1 000–2 000 kr | 🔎 [NORVI-butiken](https://shop.norvi.lk/products/norvi-iiot-ae01-r) (kontrollera in-/utgångarna före beställning) |
| 24 V DC-nätaggregat, 100 W (var 60 W: två Tonhe-ventiler på 0,5 A var pressar ett 60 W-aggregat till gränsen) | Mean Well **HDR-100-24** | DIN | – | 1 | ≈ 400–600 kr | 🔎 Elfa / Kjell |
| 24 V AC-transformator, 30 VA (ventilställdon) | Valfri skyddstransformator | DIN | Klass II | 1 | ≈ 200–400 kr | 🔎 Elfa |
| 24 → 5 V DIN-omvandlare G4 (behövs alltid) | Valfri | DIN | – | 1 | ≈ 100–200 kr | 🔎 Elfa |
| Driftrelä KR, 24 V DC, **4 växlande** | Finder **55.34** 24 V DC + sockel **94.04** | DIN-sockel | – | 1 | ≈ 150–300 kr | 🔎 Automationsdirekt / Elfa |
| Transientskydd (RC- eller diodmoduler) till kontaktor- och reläspolarna | Instickmoduler som passar varje kontaktor/relä (t.ex. ABB RV-BC till AF, Finder 99.02 till 94-seriens socklar) | Instick | – | 7 | ≈ 200–400 kr | 🔎 Automationsdirekt / Elfa |
| 1-wire-master för de fyra temperaturslingorna W20a–d | Maxim/Analog **DS2482-800** I²C 1-wire-master med 8 kanaler på ett litet kort | I²C till ESP32 | – | 1 | ≈ 100–300 kr | 🔎 Elfa / Mouser / AliExpress |
| Gränssnittsrelä K3 till radiatorpumpen | Spole 24 V, kontakt 230 V 10 A, t.ex. Finder 40.31 | DIN | – | 1 | ≈ 100–250 kr | 🔎 Elfa / Automationsdirekt |
| Gränssnittsrelä K5 för utedelens fläkt | Spole 24 V, kontakt 230 V 10 A, t.ex. Finder 40.31 | DIN | – | 1 | ≈ 100–250 kr | 🔎 Elfa / Automationsdirekt |
| Andra RS485-porten för läckagesensorn A7 (ingen NORVI har två RS485-portar) | DFRobot **DFR0627** I²C dubbel-UART + 3,3 V TTL–RS485-modul med automatisk riktning | I²C | – | 1 sats | ≈ 150–350 kr | 🔎 DFRobot / Elfa / AliExpress |
| **16-kanals I²C**-relämodul, 24 V (utgångar utöver NORVI:s egna) | **XL9535**-baserat I²C-reläkort, 24 V, med **växlande** kontakter på minst kanal 1, 2 och 11 | DIN | – | 1 | ≈ 400–800 kr | 🔎 Elfa / Automationsdirekt |
| Analoga ingångar A8 | **ADS1115**-kort (Adafruit 1085 eller kopia) + 1 %-motstånd: 2 × 10 kΩ, 2 × 22 kΩ, 1 × 10 kΩ | I²C | – | 1 sats | ≈ 80–250 kr | 🔎 Elfa / Kjell / AliExpress |
| Begränsningstermostat B7, utanpåliggande, 60 °C, automatisk återställning | Valfri utanpåliggande bimetalltermostat | Klämma | – | 1 | ≈ 150–350 kr | 🔎 Elfa / VVS-webbutik |
| Kabel W31 till B7 | LiYY 2×0,75 | – | – | ≈ 2–4 m | räknas med kablarna | 🔎 Elfa |
| Temperaturgivare i skåpet | DS18B20 (den 9:e, se hydronik) | – | – | 1 | i hydronikraden | – |

## 7. Säkerhet och ventilation (A3) (modul 6)

Ändrat 24 dec 2026, efter att kanalerna bestämts i 3D-modellen: fläkten monterad utomhus, Ø160-kanaler, uteluft in i lådans överkant och ut vid golvet. Fläkten måste ge **450–500 m³/h genom de verkliga kanalerna vid cirka 250 Pa** (inklusive mätflänsens ~30 Pa), så att flödesvakten kan bevisa 400 m³/h. (De siffrorna gäller ATEX-fläkten och 500 g fyllning. För den valda ejektorn och 400 g fyllning: bevisa 316 m³/h.)

### Fläktkontroll: Systemair EX 140A-2C (kontrollerad 24 dec 2026)

- **Är 677 m³/h vid 606 Pa en verklig arbetspunkt?** Ja. Systemairs datablad anger det som en arbetspunkt på fläktkurvan (497 W, 2,51 A där), med 1 231 m³/h friblåsande. Så vid 450–500 m³/h ger fläkten mer än 600 Pa, långt över de 250 Pa som behövs. I de verkliga kanalerna hamnar den på ungefär 650–750 m³/h (min uppskattning från kurvans form), vilket bara förkortar spolningen. Den är överdimensionerad, inte underdimensionerad.
- **Ex-märkning:** Ex db eb (h) IIC / IIB+H2 T4 Gb, kategori 2G (zon 1), certifikat Presafe 16 ATEX 8598X. Det täcker propan (IIA, T1) med marginal.
- **Varvtalsstyrning: ingen.** Systemairs manual säger att 1-fasmodellerna med "C" inte går att reglera, varken med transformator eller frekvensomriktare. Fläkten är helt enkelt på eller av. Det passar planen (normalt av, spolning, boost), men spolning och boost går med samma fulla flöde.
- **Montering utomhus:** motorn är IP65 och fläkten får monteras i valfritt läge, men manualen täcker inte utomhusbruk och gränsen är **−20 °C omgivning**. Montera den under tak eller regnhuv, och räkna med fläktens nedre gräns: dagar under −20 °C går den utanför sina märkdata.
- **Motorskydd krävs:** ett ATEX-termistorrelä (Systemair U-EK230E) måste kopplas till fläktens PTC, annars gäller inte Ex-godkännandet och garantin. Det är en extra del, och den hör hemma i skåpets 400 V-halva.
- **Pris:** Systemairs listpris för januari 2026 (Norge) är 22 600 NOK exkl. moms, cirka 26 300 kr inkl. moms. Svenska återförsäljare säljer oftast under listpris, så be om offert.

**Billigare alternativ:**
- **EX 140A-4C** (4-polig, 200 W, 660 m³/h friblåsande, 21 100 NOK): troligen **för svag**. Enligt fläktlagarna ger den ungefär 340 m³/h vid 150 Pa. Kontrollera kurvan innan den övervägs.
- **EX 140A-2** (3-fas, 17 500 NOK ≈ 20 300 kr): cirka 6 000 kr billigare, och den går att varvtalsstyra (5-stegs transformator eller Systemair FCiC2). Den kräver 400 V-matning till fläkten, en ändring av elplanen.
- **En begagnad ATEX-fläkt** (Blocket, industriöverskott) är fortfarande det billigaste sättet, för cirka 2 000–8 000 kr. Den måste vara märkt II 2G eller 3G, gasgrupp IIA eller bättre, T1–T4, och ge ≥ 450 m³/h vid 250 Pa på sin kurva.
- **24 dec 2026, kväll, valt: en ejektor driven av en vanlig fläkt utomhus, plus en gassensor; ATEX-fläkten är bara reserv.** Senare samma kväll ersattes Shelly av en Winsen ZRT510E-R290 inne i lådan (elplanen placerar den där). Före det: den begagnade fläkten ströks; se jämförelsen av fläktalternativ för det öppna valet (ny ATEX-fläkt, ejektor med vanlig fläkt, båtfläkt).** Tidigare samma dag valdes en begagnad ATEX-fläkt. Blocket, Tradera och eBay gick inte att söka automatiskt (de blockerar det), så använd söklänkarna nedan själv och skicka märkskylt och modell före köp. Vad du ska kontrollera på märkskylt och datablad: Ex-märkning med **II 2G eller II 3G**, gasgrupp **IIA, IIB eller IIC**, temperaturklass **T1–T4**; en fläktkurva som når **≥ 450 m³/h vid 250 Pa**; stosar Ø160 (eller anpassningsbara); motor IP54 eller bättre; och om den är för 230 V eller 400 V (elplanen är ritad för 230 V). Systemair EX 140(A)-2 / -2C, S&P TD Ex och Vortice CA/CMS ATEX i den här storleken brukar duga; 4-poliga versioner oftast inte.
 - Sök: [Blocket](https://www.blocket.se/annonser/hela_sverige?q=atex%20fl%C3%A4kt), [Tradera](https://www.tradera.com/search?q=atex%20fl%C3%A4kt), [eBay.de "ATEX Radialventilator"](https://www.ebay.de/sch/i.html?_nkw=atex+radialventilator), [eBay.de "Systemair EX 140"](https://www.ebay.de/sch/i.html?_nkw=systemair+ex+140), [Kleinanzeigen.de](https://www.kleinanzeigen.de/s-atex-ventilator/k0)
- **Reserv, ny från tyska butiker för cirka halva det norska listpriset:** Systemair EX 140-2 (3-fas, art. 135276) €1 070 inkl. tysk moms hos ✅ [Lüftungsmarkt](https://www.lueftungsmarkt.de/systemair-ex-140-2-atex-radialventilator-ex); EX 140-2C (230 V) cirka €1 214–1 577 hos 🔎 [Fries Luftsysteme](https://www.fries-luftsysteme.de/EX-140-2C-ATEX-Radialvent-Ex_1), 🔎 [Flachkanalmarkt](https://www.flachkanalmarkt.de/EX-140-2C-ATEX-Radialvent-Ex) och 🔎 [Aura-Nord](https://www.aura-nord.com/Systemair-Radialventilator-EX-140-2C-ATEX). Ungefär 13 000–19 000 kr plus frakt; frakt till Sverige inte bekräftad. EX 140-2C är den äldre versionen av EX 140A-2C.
- Jag hittade ingen billigare ny ATEX-fläkt gjord för Ø160-kanaler. S&P:s TD-800 Ex (II 2G IIB T3) är en möjlig kandidat; pris och kurva kräver offert.

| Del | Artikelnummer | Anslutningar | Klassning | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| **Ejektorfläkt** utomhus, blåser bara ren uteluft (valt 24 dec 2026: ejektor + gasdetektor, ingen ATEX-fläkt) | Stürmer **Unicraft RV 230** (art. 6264230), 0,75 kW radialfläkt, 888 m³/h friblåsande | Inlopp Ø100, utlopp Ø125 | 230 V 50 Hz, IP54, S1-drift, 80 dB(A) | 1 | €272,51 inkl. tysk moms (≈ 3 100–3 800 kr med frakt) | ✅ [Stürmer](https://www.stuermer-machines.com/product/metalworking-machines-benders/rv-230-6264230/), ✅ [Galaxus.ch CHF 279](https://www.galaxus.ch/en/s4/product/stuermer-unicraft-radialventilator-rv-230-ventilation-fan-54074299). Tryckkurvan är inte publicerad: fråga Stürmer om trycket vid 450–500 m³/h före beställning: 570 Pa är godtagbart, 700 Pa bra (se [calculation-check.md](calculation-check.md)) |
| Ejektorns munstycke och blandningsrör | Förminskning Ø125 → Ø63–80 som munstycke, T-stycke Ø200 (lådans frånluft kommer in från sidan), spirorör Ø200 ≈ 1,5 m som blandningsrör, övergång Ø160→200, klammer | Ø125 / Ø200 | – | 1 sats | ≈ 600–1 000 kr | 🔎 Byggmax / Hornbach / [Prisjakt](https://www.prisjakt.nu/search?search=spiralr%C3%B6r%20200). Munstyckets storlek tas fram i provet med tom låda |
| Backspjäll i lådans frånluftskanal, mellan låda och ejektor : hindrar ett blockerat utlopp från att trycka tillbaka luft in i lådan | Backspjäll, samma storlek som frånluftskanalen (Ø200 i den här stycklistan; elplanen säger Ø160) | Ø200 | – | 1 | ≈ 150–300 kr (uppskattning) | 🔎 ventilationsbutik / [Prisjakt](https://www.prisjakt.nu/search?search=backspj%C3%A4ll%20200) |
| **Propansensor inne i lådan** (vald 24 dec, ersätter Shelly). Klar att beställa; elplanen placerar den i lådans botten. Infraröd 5 V-sensor, inget Ex-certifikat | Winsen **ZRT510E-R290**, NDIR | RS485 (Modbus till ESP32), 5–12 V, < 60 mA | 0–100 % LFL, −40…+85 °C, livslängd > 15 år, listad enligt IEC/UL 60335-2-40:2022 | 1 | $34,22 för 1 st; ≈ 600–1 000 kr levererad med DHL, 25 % importmoms och hanteringsavgift (min uppskattning; fraktkostnaden visas inte) | ✅ [Winsens webbutik, köldmediesensorer](https://shop.winsen-sensor.com/collections/refrigerant-sensor) (enstaka exemplar säljs till vem som helst), [datablad](https://www.winsen-sensor.com/product/zrt510e-r290.html) |
| ~~Shelly Gas LPG~~: **köp inte** (ersatt av Winsen-sensorn) | – | – | – | 0 | 0 kr | – |
| Kringdelar till sensorn | Mean Well **HDR-15-5** 5 V DIN-aggregat; DIN-säkringsplint med 0,5 A 5×20-säkring; **gastät kabelförskruvning M16** med tätningsinsats; kabel **W23** nu en skärmad 3×2×0.5 med 3 par (t.ex. UNITRONIC Li2YCY (TP) 3×2×0.5), ≈ 5 m, räknas med kablarna | DIN / M16 / XH 5-polig | – | 1 sats | ≈ 350–700 kr | 🔎 Elfa / Automationsdirekt |
| Bara reserv, om provet med tom låda misslyckas (inte inräknat) | Systemair **EX 140-2C** ATEX-fläkt + termistorrelä U-EK230E + sats EX 140-160 | Ø160 | Ex db eb IIC T4 Gb | 0 | ≈ 17 800 kr totalt | ✅ [Lüftungsmarkt EX 140-2, €1 070](https://www.lueftungsmarkt.de/systemair-ex-140-2-atex-radialventilator-ex), 🔎 [Fries EX 140-2C](https://www.fries-luftsysteme.de/EX-140-2C-ATEX-Radialvent-Ex_1) |
| Differenstryckvakt för luftflödet, område 20–300 Pa, **ställd på ≈ 53 Pa** (400 g fyllning; efter fyllningen på märkskylten, se elplanen) | Huba Control **630** (område 20–300 Pa) eller Siemens **QBM81-3** (20–300 Pa) | 2 slanguttag | – | 1 | ≈ 400–900 kr | 🔎 Elfa / Automationsdirekt |
| Mätfläns i friskluftskanalen: skiva av 1,5 mm förzinkad stålplåt, **hål Ø125 mm**, mellan två Ø160-skarvar, tryckuttag 1 D före och ½ D efter | Egentillverkad | Ø160 | – | 1 | ≈ 100–200 kr | 🔎 plåtslagare / Biltema |
| Slang till tryckuttagen, silikon 6 mm, + slangnipplar | Valfri | – | – | 2 m | ≈ 100 kr | 🔎 Elfa / Biltema |
| Spirorör Ø160 (intag) och Ø200 (frånluft till ejektorn), förzinkat | Valfritt | Ø160 / Ø200 | – | ≈ 4–6 m | ≈ 600–1 200 kr | 🔎 [Prisjakt-sökning](https://www.prisjakt.nu/search?search=spiralr%C3%B6r%20160) / Byggmax / Hornbach |
| Böjar 90° Ø160, skarvar, klammer, tätningstejp | Valfritt | Ø160 | – | ≈ 4 böjar, 6 skarvar | ≈ 500–900 kr | 🔎 Byggmax / Hornbach |
| Backspjäll Ø160 (friskluftsintaget) | Valfritt | Ø160 | – | 1 | ≈ 200–400 kr | 🔎 Prisjakt |
| Intagshuv utomhus med insektsnät (Ø160), och regnskydd/huv på utloppet (**Ø200**) | Valfri | Ø160 / Ø200 | – | 2 | ≈ 450–900 kr | 🔎 Prisjakt / Byggmax |
| Väggenomföringar: en Ø160 (intag) och en **Ø200** (utlopp) | Valfri | Ø160 / Ø200 | – | 2 | ≈ 250–450 kr | 🔎 Byggmax / Hornbach |
| Isolering till friskluftskanalen (kall uteluft inomhus: kondens) | 30–50 mm kanalisolering med ångspärr | – | – | ≈ 3 m | ≈ 300–600 kr | 🔎 Byggmax / Hornbach |
| Regn-/snöskydd över utomhusfläkten | Egentillverkat eller köpt | – | – | 1 | ≈ 200–600 kr | 🔎 Biltema |
| Nödstopp / servicebrytare | Valfri 24 V | Panel | – | 1 | ≈ 200–400 kr | 🔎 Elfa |

## 8. Utedel (modul 5)

| Del | Artikelnummer | Anslutningar | Klassning | Antal | Pris | Var den köps |
|---|---|---|---|---|---|---|
| Utedel från uttjänt luftvärmepump, används som förvärmare för köldbäraren | Fabrikat/modell återstår att välja | Batteriets stutsar | – | 1 | ≈ 0–1 000 kr | 🔎 Blocket. **Låt en certifierad tekniker tömma det gamla köldmediet innan rör kapas** |
| EC-fläkt med 0–10 V (bara om utedelens fläkt visar sig vara en DC-fläkt som kräver sitt gamla kretskort) | Valfri 230 V EC | – | – | 0–1 (inte med i totalsumman) | ≈ 800–1 500 kr | 🔎 Prisjakt |
| Låsbar servicebrytare vid utedelen | IP65, 230 V, låsbar i frånläge | – | – | 1 | ≈ 150–300 kr | 🔎 Elfa / Elektroimportören |
| Kabel W29 till utedelens fläkt | H07RN-F 3G1.5 (gummi, för utomhusbruk) | – | – | ≈ 10 m | räknas med kablarna | 🔎 Elektroimportören |
| Rör utomhus | 28 × 1.0 Cu eller PEM 32, isolerat | Press / klämring | PN10 | ≈ 10–20 m | ≈ 1 000–2 500 kr | 🔎 VVS-webbutik / Prisjakt |
| Markstativ | Valfritt | – | – | 1 | ≈ 300–800 kr | 🔎 Hornbach / Biltema |

## Ramar och låda

Listas inte i detalj här: ramarna löser du själv. Delarna som valdes tidigare (hörnkopplingar Verpas 3D3, rör 25×25×2, L-profil 30×30×3, montageskena, gummiklädda rörklammer, packningar) finns i `design-sizing.md`, avsnittet "Senaste besluten". Lådan är nu cirka 850 × 560 × 900 mm med fyra avtagbara paneler, hydroniklådan ovanpå cirka 850 × 360 × 720 mm.

## Väntad totalsumma

**Väntat cirka 96 000 kr, troligen inom ± 6 000 kr** (inkl. moms, utan verktyg, utan ramar). Varje grupps siffra är mitten av dess rader: ett fast butikspris där det finns, annars en uppskattning. Dyrare alternativ och tillval (energimätare, IHX, EC-fläkt) räknas inte. Lådan töms av en ejektor (vanlig fläkt utomhus, vald 24 dec 2026), med en propansensor från Winsen inne i lådan; ATEX-fläkten (≈ 17 800 kr) är bara reserv om provet med tom låda misslyckas och räknas inte. ± väger ihop de osäkra raderna (alla hamnar inte högt eller lågt samtidigt) och är breddat med hälften eftersom några tidigare uppskattningar visade sig vara för låga.

| Grupp | Väntat kr | Spann kr |
|---|---|---|
| 1. Kompressor | ≈ 11 900 | 11 200–12 600 |
| 2. Köldmediekrets | ≈ 16 000 | 11 000–21 000 |
| 3. Hydronik (inkl. 80 L expansionskärl för värme) | ≈ 19 100 | 15 700–22 500 |
| 4. Ackumulatortank och radiatorsida (blandningsventil, backventil, säkerhetsventil för tappvatten, radiatorshunt och pump) | ≈ 6 600 | 1 600–11 600 |
| Poolvärme | ≈ 1 500 | 1 000–2 000 |
| 5 + 6. Elskåp (inkl. omriktare, K3, K5, relämodul, ≈ 80 m kabel) | ≈ 27 400 | 21 600–32 600 |
| 7. Säkerhet och ventilation (ejektor + propansensor från Winsen) | ≈ 10 900 | 8 200–13 600 |
| 8. Utedel (inkl. servicebrytare) | ≈ 3 100 | 1 500–4 600 |
| **Totalt** | **≈ 96 000 ± 6 000** | |
| Om en ny köldbärarpump måste köpas i stället för att återanvända den gamla värmepumpens (Wilo Varios PICO-STG från Pumpa.eu) | + ≈ 3 500 | ≈ 99 500 totalt |

### Delar från gamla värmepumpar (26 dec 2026)

Tanken är att återanvända delar från skrotade bergvärmepumpar där det går, även från den befintliga den gamla värmepumpen. Den väntade totalsumman ovan räknar fortfarande nya delar; besparingen nedan dras av om en donator dyker upp. Sök på Blocket efter "bergvärmepump defekt", "bergvärmepump reservdelar" eller "värmepump skrotas"; trasiga aggregat med död kompressor går ofta för 0–1 500 kr.

**Bra donatorer** (vanliga i Sverige, vattensida och el lätt att plocka ut): NIBE F1145 / F1245 / F1155 / F1255, CTC EcoHeat 300–400 / GSi, IVT Greenline / 490 / Premiumline, Thermia Diplomat / Atec / Optimum, Bosch Compress 7000. Nyare modeller (från cirka 2010) har oftare varvtalsstyrda pumpar (PWM), vilket den här konstruktionen vill ha. **Kontrollera varje märkskylt**; fabrikat och årsmodeller varierar mycket.

| Rad i stycklistan | Återanvända från donator? | Vad som ska kontrolleras | Nypris i stycklistan | Besparing vid återbruk |
|---|---|---|---|---|
| Köldbärarpump | **Återanvänds redan** (den gamla värmepumpens) | – | 0 | – |
| Värmebärarpump (ALPHA2 GO, PWM) | **Ja** | En Grundfos UPM2/UPM3/UPML/UPM GEO eller Wilo Yonos/Stratos Para med **PWM-ingång** (4-polig signalkontakt); 180 mm, G1½. En 3-stegspump går bara på ett fast varvtal. Vrid axeln för hand; ingen rost vid tätningen | 3 000–3 800 kr | ≈ 3 000–3 800 kr |
| 3-vägsventil för varmvatten + ställdon | **Bara om den är 24 V och billig**: den nya Tonhe-ventilen kostar ≈ 850 kr, så en donator sparar lite | Donatorernas ställdon (NIBE VST, ESBE ARA6xx) är ofta för **230 V** | ≈ 850 kr | ≈ 800 kr (ventil) upp till ≈ 3 000 kr (med ett 24 V-ställdon) |
| Förbikopplingsventil för utedelen + ställdon | **Samma som ovan** | Samma | 3 050 kr | ≈ 800–3 000 kr |
| Poolventil + ställdon (väntar på OK) | **Samma som ovan**; den gamla värmepumpens egen shunt för Kurva 2 är redan tänkt som radiatorshunt | Samma | 1 800–3 000 kr | ≈ 800–2 400 kr |
| Expansionskärl 80 L | **Bara delvis**: donatorer har inbyggda kärl på 8–18 L | Använd ett donatorkärl bara som tillägg till det befintliga; kontrollera att förtrycket håller och att membranet inte är trasigt | 1 000–2 000 kr | ≈ 0–500 kr |
| Partikel-/smutsfilter, kulventiler, flexibla slangar, avluftare | **Ja** | Filterkulventiler för köldbärare (med sil) och unionskopplingar är ofta i gott skick. Slangar: inga sprickor eller hårt gummi; EPDM bara på köldbärarsidan (etanol) | 1 900–3 800 kr | ≈ 800–1 500 kr |
| Elpatron 3 × 2 kW | **Kanske** | De flesta donatorer har elpatronen inbyggd i ett eget kärl. Går bara att återanvända som **skruvpatron** vars gänga (ofta R1½" eller R2") passar ackumulatortankens muff, med termostat upp till 75–80 °C och överhettningsskydd med manuell återställning | 800–1 500 kr | ≈ 0–1 200 kr |
| Kontaktorer K1, K2a–c, reläer | **Kanske** | Donatorernas kontaktorer har oftast **spolar för 230 V AC**; planen använder 24 V-spolar. Användbara bara i 24 V-utförande, eller om planen ändras. Kontrollera AC-1-märkning ≥ 20 A och inga brända kontakter | 1 500–2 600 kr | ≈ 0–1 200 kr |
| 24 V AC-transformator, DIN-plintar, förskruvningar, kabel | **Ja** | Märkeffekt (VA) och inga värmeskador | 500–1 000 kr | ≈ 200–500 kr |
| Säkerhetsventiler, jordfelsbrytare, dvärgbrytare, huvudbrytare | **Nej, köp nytt** | Säkerhetsdelar är billiga och åldras; en gammal jordfelsbrytare är kanske inte typ A | – | 0 |
| Temperaturgivare | **Nej** | Donatorer använder NTC-givare; planen använder DS18B20 på en buss | – | 0 |
| Allt på propansidan: kompressor, plattvärmeväxlare, pressostater och tryckgivare, expansionsventil, torkfilter, synglas, koppar, vibrationsdämpare | **Nej, köp nytt** | Donatorernas delar är gjorda för R407C/R410A/R134a, är inte godkända för propan, innehåller fel olja, och allt elektriskt skulle sitta i propanlådan. Kompressorns omriktare är anpassad till sin egen kompressor | – | 0 |
| Elskåp, omriktare, ESP32, ejektorfläkt, gassensor | **Nej** | Finns inte i användbar form i donatorer | – | 0 |

**Möjlig besparing: cirka 6 000–12 000 kr** om en donator ger en PWM-värmebärarpump, två eller tre ventilhus med 24 V-ställdon, filtren och slangarna och en 24 V-transformator (min uppskattning; minus donatorns pris). Den mest värdefulla enskilda delen är **värmebärarpumpen** (≈ 3 400 kr), därefter **24 V-ställdon** (≈ 2 200 kr styck). Den väntade totalsumman står kvar på cirka 96 000 kr tills delar faktiskt hittas. Om den gamla värmepumpens shunt och värmebärarpump återanvänds som radiatorshunt och radiatorpump försvinner ytterligare ≈ 2 750 kr.

### Vad som avgör slutpriset (störst först)

| Rad | Väntat (uppskattning) | Kan bli | Vad som avgör |
|---|---|---|---|
| Ackumulatortank med tappvattenväxlare, begagnad | 1 500 | 0–3 000 | Ett begagnat fynd |
| Kondensor H62L-CZ 111B8363 | 3 500 | 2 500–4 500 | Pris på förfrågan |
| Förångare H39L-EZU 111B8655 | 3 000 | 2 000–4 000 | Pris på förfrågan |
| Kompressorns omriktare Coolvert | 7 250 | 6 500–8 000 | Pris på förfrågan |
| Rör utomhus | 1 750 | 1 000–2 500 | Var utedelen står |
| R290, kylkvalitet | 1 500 | 1 000–2 000 | En offert från Kylma eller Refrico |

Resten av raderna är butikspriser eller små uppskattningar som ändrar totalsumman med högst några hundralappar.

## Kvar att reda ut före beställning

- Sanhua: R290-versionen av DPF 2.0C med PED/CE-papper, SEC611-**R6** (inte R4) och koden för SP02. Be BRGroup eller Sanhua Europe om en offert som omfattar ventil, spole, regulator, SP02 och båda tryckgivarna.
- Danfoss ACB-koder för HP- (≈ 27 bar(g), manuell återställning) och LP-pressostaten (1,5 bar(g)), och en R290-godkänd synglasvariant.
- APB42: lager, frakt till Sverige, stutsmått, om gummifötter följer med, kopplingslådans kapslingsklass (fråga Frigopartners före beställning; de öppnar igen 11 jan).
- Pris och leverans för Coolvert från ASB Drives eller en annan Invertek-återförsäljare.
- Köldbärarpump: foto på märkskylten till den gamla värmepumpens köldbärarpump (flöde/tryck och varvtalsstyrning). Wilo Varios PICO-STG är bara ett reservalternativ; den kräver Wilos OK för 28–30 % etanol vid −8 °C innan den någon gång köps.
- Ejektor: be Stürmer om tryckkurvan för RV 230, prova sedan ejektorn på den tomma lådan (före all propan) och prova ut munstycket. Om den inte räcker, köp ATEX-fläkten (reserv).
- Täta det gamla öppna ventilationsröret i värmepumpsrummet (det slutar i ett rum på övervåningen) gastätt innan propan fylls på.
