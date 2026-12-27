# Bygg- och monteringsanvisning

Så bygger du värmepumpen steg för steg, från tomt rum till första start. Skriven 26 dec 2026 utifrån den aktuella konstruktionen: [README](../README.md), [stycklistan](BOM.md), [elplanen](electrical-wiring-plan.md) med dess [ritningar](wiring/README.md), [beräkningskontrollen](calculation-check.md) och [frikyla](frikyla.md).

Inget är byggt eller provat ännu, så räkna med att rätta texten efter hand.

**Så läser du den**

- Gör delarna i ordning. Varje del slutar med en **Stoppunkt**: gå inte vidare förrän allt där stämmer.
- **†** märker ett värde som inte finns i våra konstruktionsdokument. Det kommer från en tillverkares anvisning eller från vanlig verkstadspraxis, och källorna står sist.
- **⛔ Lucka** märker något som konstruktionen ännu inte svarar på. Alla luckor är samlade i [Vad som måste redas ut först](#vad-som-måste-redas-ut-först).
- Tryck är manometertryck och skrivs bar(g): 0 betyder samma tryck som luften omkring dig.

![Hela anläggningen med de sex modulerna numrerade](../images/plant-overview-sv.png)

## Hela bygget i korthet

| Del | Vad du gör | Modul |
|---|---|---|
| [1](#del-1-mät-beställ-förbered-rummet) | Mät, beställ, förbered rummet | – |
| [2](#del-2-propanlådan-och-dess-ventilation) | Bygg den tomma propanlådan och visa att ventilationen fungerar | 1, 6 |
| [3](#del-3-provmontera-propankretsen-utan-värme) | Provmontera propankretsen utan värme | 1 |
| [4](#del-4-skyddsgas-inuti-vid-lödning) | **Löd med skyddsgas inuti** | 1 |
| [5](#del-5-tryckprov-med-kvävgas) | Tryckprov med kvävgas | 1 |
| [6](#del-6-vattenlådan) | Vattenlådan: pumpar, ventiler, slangar | 2 |
| [7](#del-7-ackumulatortanken-radiatorsidan-och-poolen) | Ackumulatortank, radiatorsida, pool | 3 |
| [8](#del-8-utedelen) | Utedel | 5 |
| [9](#del-9-elskåpet-och-kablarna) | Elskåp och kablar | 4 |
| [10](#del-10-prova-allt-utan-propan) | Prova allt utan propan | alla |
| [11](#del-11-byt-över-från-den-gamla-värmepumpen) | Byt över från den gamla värmepumpen, fyll köldbärare och vatten | 2, 3, 5 |
| [12](#del-12-vakuum) | Vakuum | 1 |
| [13](#del-13-fyll-propanen) | Fyll propanen | 1 |
| [14](#del-14-första-starten) | Första starten | alla |
| [15](#del-15-finjustering-märkning-och-logg) | Finjustering, märkning och logg | alla |

Delarna 6, 7, 8 och 9 kan göras i valfri ordning, eller medan du väntar på propandelar. Huset får sin värme från den gamla värmepumpen fram till del 11, så planera del 11 till en tid på året utan uppvärmning.

## Regler som alltid gäller

1. **Ingen propan i huset före del 13.** Förvara flaskan utomhus och köp en liten.
2. **Inga gnistor i propanlådan.** Sätt aldrig ett relä, en kopplingsplint, en stickkontakt eller en vanlig strömbrytare där inne. Den enda kontakt som är tillåten är propansensorns egen, och den rörs bara när dess säkring är urtagen.
3. **Innan du öppnar lådan efter del 13:** kontrollera att propansensorn visar **0 %**. Gör den inte det, kör fläkten för hand tills den gör det. Lås sedan huvudbrytaren i frånläge.
4. **Vänta 10 minuter† efter att du slagit ifrån** innan du rör kompressorns omriktare. Den lagrar en farlig spänning.
5. **Löd aldrig på en krets som har innehållit propan** förrän den är tömd, evakuerad och genomspolad med kvävgas.
6. **Bara kvävgas vid tryckprov.** Aldrig syrgas (den exploderar med olja) och aldrig tryckluft.
7. **Vädra rummet när du använder kvävgas.** Den luktar inte och tränger undan syret i ett litet källarrum. Håll dörren öppen och led om möjligt utloppet utomhus. Kedja fast flaskan i något stabilt.

## Vad som måste redas ut först

De här punkterna stoppar ett steg eller gör det till en gissning. Resten av bygget kan börja utan dem.

| # | ⛔ Lucka | Stoppar | Vem kan svara |
|---|---|---|---|
| 1 | **Programmet till värmepumpens ESP32 är inte skrivet.** Planen är att bygga det på ESPHome. Det behöver också ett serviceläge (se [del 10](#del-10-prova-allt-utan-propan)) | Delarna 10, 12–14 | Projektets arbete med styrprogrammet |
| 2 | **Motordata till omriktaren.** Känt: 6 poler, 1,21 Ω, 45–360 Hz. Saknas: märkström bekräftad för omriktaren, mot-EMK och de två induktanserna (Ld, Lq) | Del 14 | Kompressorsäljaren eller Invertek |
| 3 | **Högsta provtryck på kompressorns sugsida.** Databladet anger bara 31,5 bar(g) för den varma sidan | Provet vid 30 bar(g) i del 5 | Kompressorsäljaren |
| 4 | **Kompressorns rördimensioner, kopplingslåda, hylsornas hål** | Beställning av vibrationsdämpare, bultar och förskruvning; del 3 | Kompressorsäljaren |
| 5 | **Artikelkoder för HP- och LP-pressostat**, och hur de ansluts (gängade eller lödda) | Delarna 3 och 5 | Danfoss-grossist |
| 6 | *Löst 26 dec 2026:* kompressorn behöver ingen värmare. Efter ett långt stopp startar styrningen den mjukt i stället | – | – |
| 7 | *Löst 26 dec 2026:* utedelens fläkt får relä K5, kabel W29 och en låsbar brytare vid utedelen | – | – |
| 8 | **Ledarfärgerna på expansionsventilens spole.** [Manualen till SEC611 och SP02](https://cdn.sanhuaeurope.co.uk/new_content/static/uploads/files/installation_instructions/en/ii-sec611-r6-sp02-en-20240423-1737967251.pdf) har plintarna och ett kommando som håller ventilen öppen (register 40073), men inte färgerna | Delarna 4, 9, 12 | Sanhua-återförsäljaren |
| 9 | **Är fläkten stark nog?** Dess tryckkurva är inte publicerad | Del 2 ger svaret | Själva provet |
| 10 | **Var står den gamla värmepumpen**, och kan den nya enheten byggas klart bredvid den? | Planeringen av del 11 | Du |
| 11 | **Urtag för omriktarens kylflänsar** (storlek 2, genom plåten) | Del 9 | Inverteks ritning |
| 12 | **Certifikat för hantering av propan.** Naturvårdsverket säger att de nya EU-reglerna kräver ett även för kolväten, men att de nya certifikaten ännu inte kunde utfärdas. Sidan säger inte vad som gäller för din egen anläggning hemma | Delarna 12–13 | Naturvårdsverket |

**Finns inte i stycklistan:** plåt, ram och packningar till lådan, eftersom du löser lådan själv.

## Verktyg att låna

- **Lödning:** brännare, våta trasor eller värmepasta, röravskärare, gradverktyg, bockfjädrar eller rörbockare för 5/8", 3/8", 5/16" och 1/4".
- **Kvävgas:** syrefri kvävgas, en provregulator till minst 40 bar och en **flödesmätare som visar 1–10 liter per minut**.
- **Provning:** manometer till minst 40 bar, läckspray, elektronisk läcksökare för propan.
- **Propan:** vakuumpump och slangar gjorda för brännbara köldmedier (A3), vakuummeter i mikron, verktyg för att ta ur ventilinsatser, våg med steg om 1 g, klämtermometer.
- **Luft:** luftflödesmätare för kanaler, rökpenna eller rökelse.
- **El:** multimeter, isolationsprovare, instrument för jordslingimpedans.

---

## Del 1: Mät, beställ, förbered rummet

**Mät**

- [ ] Rummets bredd, och avståndet från värmepumpens plats till vänster vägg. Lådan är 850 mm bred. Den behöver minst 50 cm till skåpväggen.
- [ ] Höger vägg: är det en yttervägg, hur tjock är den och var är marken utanför?
- [ ] Utomhus: inget fönster, ingen dörr, källaröppning eller luftintag inom 1 m från där frånluften ska mynna.
- [ ] Väggen mot tankrummet. Är den tjockare än 20 cm måste tanken eller skåpet flyttas.
- [ ] Vägen in för tanken: dörrbredder, och takhöjden jämfört med tankens resningshöjd.
- [ ] Varje kabelväg, plus 0,3 m. Längderna i elplanen är uppskattningar.

**Beställ i den här ordningen**

1. Fläkt, kanaler och material till lådan. Del 2 avgör om ventilationsidén över huvud taget fungerar.
2. När del 2 är godkänd: kompressor, plattvärmeväxlare, ventilsats och övriga propandelar.
3. Vattendelar, skåp och kablar när du vill. Köp tanken så fort en bra begagnad dyker upp.

**Förbered rummet**

1. **Täta det gamla ventilationsröret** som mynnar på övervåningen. Sätt på ett lock eller en plugg gastätt och avsluta med silikon. Annars kan det föra läckt propan till ett boningsrum.
2. Gör de två hålen i väggen. Centrumhöjderna räknas från marken utanför:

 | Hål | Storlek | Höjd | Läge |
 |---|---|---|---|
 | Frånluft, kanal Ø200 | cirka 210 mm | 38 cm | i linje med lådans framsida |
 | Friskluft, kanal Ø160 | cirka 170 mm | 20 cm | i linje med lådans baksida |

3. Gör hålen för köldbärarrören och kablarna till utsidan, och tre hylsor genom väggen till tankrummet.
4. Ställ tanken i sitt rum innan annat står i vägen (del 7).
5. Kontrollera att golvet är plant där lådan ska stå. Kompressorn får luta högst 5°†.

**Stoppunkt:** det gamla röret är tätat, väggarna är uppmätta och inget utomhus ligger närmare än 1 m från frånluften.

---

## Del 2: Propanlådan och dess ventilation

Det här är modul 1 och 6, utan några propandelar. Bygg och prova den först: om det inte fungerar har du bara lagt pengar på kanaler och en fläkt.

### 2A. Bygg lådan

1. Skruva ihop kantramen av L-profil 30 × 30 × 3 mm, yttermått cirka **850 bred × 560 djup × 900 hög mm**.
2. Montera den inre ramen av montageskena. Den bär plattvärmeväxlarna och står på golvet, så att alla paneler kan tas av.
3. Skruva fast plåtarna (1,5–2 mm förzinkat stål) med en skruv minst var 150 mm.
 - Täta de fasta skarvarna med silikon.
 - De fyra servicepanelerna får en gummipackning av **NBR eller neopren**, inte EPDM, eftersom propan får EPDM att svälla. Använd M6 blindnitmuttrar.
4. Gör öppningarna:

 | Öppning | Var |
 |---|---|
 | Frånluft, Ø200 | höger sida, vid golvet |
 | Friskluft, Ø160 | höger sida, högst upp |
 | 4 rörhål, Ø34 mm | taket |
 | 2 små hål för avluftningsreturer, ½" | taket |
 | Kabelplåt med egen packning | vänster sida, högt upp |

5. Dra en jordledare från varje panel till ramen, mot ren metall: 4 mm² till varje panel och 6 mm² från ramen till jordskenan.
6. Stäng alla oanvända hål med täta pluggar.

### 2B. Bygg ventilationen

Fläkten kommer aldrig i kontakt med luft från lådan. Den blåser ren uteluft genom ett munstycke, och strålen drar med sig luften ur lådan.

1. **Friskluft (Ø160):** huv med insektsnät, 1,7 m över marken → backspjäll → genom väggen → **strypfläns** → lådans överkant.
 - Flänsen är 1,5 mm stål med ett skarpkantat hål **Ø125 mm**.
 - Lämna minst 0,8 m rak kanal före den och 0,5 m efter.
 - Tryckuttag: ett 160 mm före flänsen, ett 80 mm efter den.
 - Isolera kanalen inomhus, annars droppar den.
2. **Frånluft (Ø200):** från lådans botten → **backspjäll** som öppnar bort från lådan → upp → genom väggen → in i sidan på blandningsröret. Inga lågpunkter.
3. **Blandningsrör:** Ø200, cirka 1,5 m långt, längs väggen, med den öppna änden 38 cm över marken.
4. **Fläkt och munstycke:** munstycket pekar längs blandningsrörets mitt. Börja med en öppning på **70–75 mm**. Fläktens intag måste vara minst 2,3 m från frånluftens mynning.
5. Regnskydd över fläkten. Jorda förbi varje kanalskarv och flexibel del (4 mm²).
6. **Flödesvakt:** på väggen inomhus, högre än tryckuttagen, med slangarna lutande ner mot kanalen.

### 2C. Prova den tomma lådan

Mata fläkten från ett vanligt uttag tills vidare. Alla paneler på, alla hål pluggade.

1. Mät lufthastigheten i Ø160-kanalen i flera punkter tvärs över den och ta medelvärdet.

 | | Luftflöde | Medelhastighet i Ø160 | Tryck över flänsen |
 |---|---|---|---|
 | Måste visas för 400 g propan | 316 m³/h | 4,4 m/s | cirka 53 Pa |
 | Ställ vakten här (+5 % flöde) | 332 m³/h | 4,6 m/s | cirka 58 Pa |
 | **Sikta på det här** | **365 m³/h** | **5,0 m/s** | **cirka 71 Pa** |

2. För lite luft? Prova munstycken mellan 63 och 80 mm och anteckna varje resultat. Kontrollera att backspjället öppnar helt.
3. Håll rök vid varje skarv. Den ska dras **in** överallt. Lådan bör ligga minst 20–50 Pa under rummets tryck.
4. Blockera friskluftshuven: värdet över flänsen ska falla till nästan ingenting. Blockera sedan frånluftens mynning: backspjället ska stänga och ingen rök får komma ut ur lådan.
5. Ställ in vakten, helst i milt väder. Kall vinterluft visar cirka 12 % för högt.

**Stoppunkt:** 365 m³/h uppmätt, och rök dras in vid varje skarv. Om inget munstycke ger mer än 332 m³/h, stanna här. Reserven är ATEX-fläkten i stycklistan.

---

## Del 3: Provmontera propankretsen utan värme

Passa ihop allt utan värme först. Varje rör ska vara kapat, bockat och upphängt innan brännaren tänds. Ta av panelerna och vänta med vattenlådan, så att du kommer åt från alla håll.

### Var allt sitter

1. **Kompressorn** på sina fyra gummifötter på sin egen bottenplatta, till vänster. Använd distanshylsorna. Mät deras hål innan du köper bultar: M8 för cirka 8,5–9 mm, M10 för cirka 10,5–11 mm. Dra bara tills hylsan är klämd, så att gummit fortfarande kan röra sig. **Låt gummipluggarna sitta kvar i rören.**
2. **Förångaren** bredvid, stående på sin hylla med en gummilist. Dess sugutlopp måste sitta **högre** än kompressorns sugrör.
3. **Kondensorn** på andra sidan, stående, med hetgasinloppet uppåt.
4. Kläm fast varje plattvärmeväxlare med två montageskenor och två M8-stänger på halva höjden.
5. Lämna **100 mm fritt runt varje lödfog**, så att en brännare får plats nu och vid en senare reparation.

### Vilken anslutning är vilken

| Del | Anslutning | Kopplas till |
|---|---|---|
| Kondensor, propansida | överst, 5/8" | hetgas från kompressorn |
| | nederst, 1/4" | vätskeledning ut |
| Kondensor, vattensida (G1¼) | nederst | vatten in |
| | överst | vatten ut |
| Förångare, propansida | nederst, 8,2 mm (rör 5/16") | från expansionsventilen |
| | överst, 5/8" | sug till kompressorn |
| Förångare, köldbärarsida (G1) | överst | köldbärare in |
| | nederst | köldbärare ut |

![Värmeväxlare och rör i lådan](../images/hx-ports-closeup.png)

### Rören

| Rör | Dimension | Regel |
|---|---|---|
| Sug, förångare → kompressor | 5/8" × 1,0 | faller hela vägen till kompressorn. Ingen svacka eller U-böj |
| Hetgas, kompressor → kondensorns topp | 3/8" × 0,8 | under 1,5 m |
| Vätska, kondensor → ventil → förångare | 5/16" × 0,8 | så kort som möjligt, högst 0,5 m mellan delarna |

Vätskeledningen i ordning, från kondensorns nedre utlopp:

**kondensor → serviceuttag → torkfilter → synglas → expansionsventil → förångare**

- **Torkfilter:** pilen pekar mot synglaset.
- **Expansionsventil:** aldrig med motorn hängande nedåt. Håll den upprätt, inom 15°†.
- **Reduceringar:** 5/8" till 3/8" vid kondensorns topp, 1/4" till 5/16" vid dess botten, 5/16" till 3/8" på båda sidor om torkfiltret och synglaset, och 1/4" på båda sidor om ventilen.

### Uttag, pressostater och givare

Sätt givare och uttag på ovansidan av vågräta rör, på raka bitar, aldrig på en sidogren.

| Var | Vad |
|---|---|
| Hetgasröret, inom 150 mm från kompressorn | HP-pressostat (27 bar(g)), serviceuttag, termostat 120 °C, temperaturgivare |
| Sugröret, 200–300 mm före kompressorn | LP-pressostat (1,5 bar(g)), serviceuttag, tryckgivare, temperaturgivare |
| Hetgasröret | den andra tryckgivaren |
| Vätskeledningen, direkt efter kondensorn | serviceuttag för propan |

Tryckgivarna skruvas på ett uttag med ventilinsats, så att de kan bytas senare. Givarna som kläms utanpå röret monteras efter tryckproven.

### Gör två enheter

- **A: rörkretsen.** Kondensor, vätskeledning, ventil, förångare och rör som slutar i två öppna ändar för kompressorn.
- **B: två korta rör till kompressorn**, ett för hetgas och ett för sug, vart och ett med sin vibrationsdämpare, sina uttag och sin pressostatanslutning. Montera dämparna raka, i linje med kompressorns axel, så som tillverkaren visar.

Därefter återstår bara några få lödfogar vid själva kompressorn.

**Stoppunkt:** varje rör passar utan tvång, det är 100 mm fritt runt varje lödfog och sugröret faller hela vägen.

---

## Del 4: Skyddsgas inuti vid lödning

**Kvävgas måste strömma långsamt genom röret under varje enskild lödning.** Het koppar reagerar med luft och får svarta flagor på insidan. De lossnar senare och täpper till 2 mm-öppningen i expansionsventilen och de smala kanalerna i plattvärmeväxlarna. Det syns inte från utsidan och går inte att rengöra bort.

![Var kvävgasen går in och ut](../images/nitrogen-while-brazing-sv.svg)

### Gasen i korthet

| När | Flöde | Hur länge |
|---|---|---|
| **Före lågan:** spola ut luften | cirka 10 liter per minut† | minst 2 minuter† |
| **Medan du löder** | **1–2 liter per minut†** | hela tiden |
| **Efter sista värmningen:** låt den vara på | 1–2 liter per minut† | **tills du kan hålla handen på fogen**, minst 5 minuter†, cirka 10 vid en plattvärmeväxlare† |

- **Kontrollera flödet vid utloppet.** Du ska nätt och jämnt känna det på ett vått finger.
- **Täta aldrig utloppet.** Då byggs tryck upp som blåser hål i lodet. Utloppet är ett löst lock med ett hål på 2–3 mm†.
- **För mycket flöde är också dåligt.** Det kyler fogen och trycker ut lodet.
- **Ställ in flödet med en flödesmätare**, inte med manometern på flaskan.

### Innan du tänder brännaren

1. **Kontrollera att gasen kommer igenom expansionsventilen.** Blås kvävgas försiktigt genom den. Om den är stängd når ingen gas fogarna bakom den. Öppna den helt med dess motor och SEC611 på arbetsbänken. Dra ur motorkontakten **medan ventilen är öppen** och slå först därefter ifrån strömmen, eftersom superkondensatorn stänger ventilen vid strömavbrott. ⛔ Lucka 8.
2. Ta av motorn från ventilen. Den tål inte värme.
3. Ta ur ventilinsatserna ur alla serviceuttag.
4. Rengör varje fog tills den blänker. Lämna inga spån i röret.
5. Propan, etanol och lösningsmedel ut ur rummet, brandsläckare nära, dörren öppen.

### Vilket lod

| Fog | Lod |
|---|---|
| Koppar mot koppar | 15 % silver med fosfor, inget flussmedel |
| Koppar mot plattvärmeväxlare, mässing eller stål | minst 45 % silver† med flussmedel. **Aldrig fosforlod**: det gör stålfogar spröda |
| Kompressorns rör | kontrollera med magnet och med säljaren. Är de av stål, använd typen med 45 % |

### Omgång 1: rörkretsen (enhet A)

**Kvävgas in** i det öppna hetgasröret. **Kvävgas ut** ur det öppna sugröret, genom ett lock med ett litet hål. Då passerar den kondensor, torkfilter, synglas, ventil och förångare i normal riktning.

1. Löd allt utom torkfiltret. Kontrollera före varje fog att gas kommer ut på bortre sidan av den.
2. **Skydda delarna mot värmen:**
 - Plattvärmeväxlare: våt trasa runt anslutningen, lågan riktad bort från plattorna, aldrig över 800 °C†.
 - Expansionsventil och synglas: våt trasa hela tiden.
3. **Torkfiltret sätts in sist.** Ta ur dess pluggar först när allt annat är klart, eftersom det suger åt sig fukt ur luften. Linda in det i en våt trasa: det tål bara 120 °C†. Stäng kretsen direkt efteråt.
4. Låt kvävgasen gå tills allt är handvarmt. Stäng sedan ändarna.

### Omgång 2: rören till kompressorn (enhet B)

Löd de två korta rören på arbetsbänken, en bit från kompressorn. **In** i ena änden, **ut** i den andra. Montera HP-pressostaten och ventilinsatserna när rören är kalla. LP-pressostaten väntar till steg 5C.

Tryckprova nu A och B **innan de kopplas till kompressorn**: gör [steg 5A](#5a-hållfasthetsprov-33-barg-utan-kompressorn) och kom sedan tillbaka hit.

### Omgång 3: kompressorn

Kompressorns olja suger åt sig fukt, så ha allt redo och bli klar **inom cirka 15 minuter†** från att gummipluggarna dras ur.

1. Dra ur pluggarna. Det kan finnas lite tryck bakom dem.
2. **Rör B på respektive kompressorrör.** Kompressorn stoppar flödet, så led in kvävgasen genom ett tunt rör (4–6 mm) som skjuts in genom den öppna röränden tills det är strax förbi fogen. Gasen går ut genom samma öppna ände, runt det tunna röret. Våt trasa på kompressorröret. Dra ut det tunna röret när fogen är handvarm.
3. **De två fogarna mellan B och A.** Ta ur insatserna ur serviceuttagen.
 - **Kvävgas in** vid uttaget på vätskeledningen.
 - **Hetgasfogen:** ut genom hetgasuttaget vid kompressorn. Håll suguttaget stängt.
 - **Sugfogen:** ut genom suguttaget vid kompressorn. Håll hetgasuttaget stängt.
4. Ha våta trasor på vibrationsdämparna och HP-pressostaten medan du löder intill dem. Låt gasen vara på tills den sista fogen är handvarm. Sätt tillbaka insatser och lock, med lite kvävgas kvar inuti (cirka 0,5 bar(g)†).
5. Tvätta bort allt flussmedel med varmt vatten och borste. Kvarvarande flussmedel fräter på metallen och kan dölja en läcka.

**Stoppunkt:** varje fog har en jämn ring av lod hela vägen runt. Såga itu en provfog gjord på spillrör med samma gasflöde: insidan ska vara ren koppar, inte svart. Gör det provet **före** de riktiga fogarna.

---

## Del 5: Tryckprov med kvävgas

Ett rör som spricker vid 33 bar är farligt. Stå vid sidan om, bär skyddsglasögon, höj trycket långsamt och dra aldrig åt eller löd något under tryck. Gör hållfasthetsprovet med en stabil skiva mellan dig och rören.

### 5A. Hållfasthetsprov, 33 bar(g), utan kompressorn

Prova enhet A och båda rören i enhet B.

1. **Får inte sitta på:** kompressorn, de båda tryckgivarna, LP-pressostaten. Lock på deras uttag.
2. HP-pressostaten får sitta kvar om dess datablad tillåter minst 33 bar(g).
3. Expansionsventilen måste vara öppen, annars provas inte halva kretsen.
4. Höj i steg: **5 → 15 → 25 → 33 bar(g)**†. Vänta några minuter och lyssna vid varje steg.
5. Om HP-pressostaten sitter på: mät den med en multimeter. Den ska bryta vid cirka **27 bar(g)**. Anteckna värdet och återställ den efteråt.
6. Håll 33 bar(g) i 30 minuter†. Inget får bukta, knaka eller sjunka.
7. Sänk trycket långsamt, och utomhus om du kan.

Gå nu tillbaka till [omgång 3](#omgång-3-kompressorn).

### 5B. Täthetsprov av hela kretsen, 30 bar(g)

Nu sitter kompressorn på, men fortfarande inga tryckgivare och ingen LP-pressostat.

1. ⛔ Lucka 3: gå bara till 30 bar(g) om säljaren bekräftar att kompressorns sugsida tål det. Stanna annars vid det tryck de anger.
2. Höj långsamt. Vid **10 bar(g)**, läckspray på varje fog. Sedan upp till provtrycket och spraya igen.
3. Anteckna tryck, temperatur och tid. **Låt det stå i 24 timmar†.** Trycket ändras cirka **0,1 bar för varje grad** som rummet ändras. Allt utöver det är en läcka.
4. Bubblor? Släpp ut allt tryck, löd om med strömmande kvävgas och gör om täthetsprovet från början.

### 5C. Montera givarna, lämna kretsen vid 10 bar(g)

1. Sänk trycket till **10 bar(g)**. Skruva på de båda tryckgivarna och LP-pressostaten. Om en anslutning saknar ventilinsats måste kretsen tömmas först.
2. Läckspray på dessa anslutningar.
3. Kläm fast termostaten och temperaturgivarna på rent rör med värmeledningspasta och isolera över dem. Suggivaren: efter förångaren, på rörets övre halva.
4. **Lämna 10 bar(g) kvävgas i kretsen under delarna 6–11.** Då förblir LP-pressostaten sluten och läckregeln i styrningen tyst, så att elproven fungerar. Det avslöjar också en långsam läcka under veckorna.

**Stoppunkt:** 33 bar(g) höll utan kompressorn, täthetsprovet höll i 24 timmar, inga bubblor, HP-pressostaten bröt vid cirka 27 bar(g). Skriv in siffrorna i [loggen](#provlogg).

---

## Del 6: Vattenlådan

Modul 2, cirka **850 × 360 × 720 mm**, ovanpå propanlådan. Här finns ingen propan, bara köldbärare och värmevatten.

1. Bygg ramen och skruva fast den i propanlådans tak.
2. Montera de **fyra skottkopplingarna i taket** (G1, i Ø34-hålen) med O-ringar. Det är här propanlådan hålls tät.
3. Inne i lådan: flexibla slangar från varje plattvärmeväxlare till skottkopplingarna, cirka 0,5 m till de övre anslutningarna och 1,0 m till de nedre. Använd planpackningar, inget lin. Kondensorn har G1¼-gänga, så den behöver övergångar till G1.
4. Ovanför varje skottkoppling, i den här ordningen: **avtappnings-/påfyllningsventil → dykficka → avstängningsventil**.
5. Bygg de två kretsarna:

 | Krets | Ordning i flödesriktningen |
 |---|---|
 | **Köldbärare** | från marken → smutsfilter (0,5 mm) → frikylans avstick → förångare → utedelens ventil → (utedel) → tillbaka till marken |
 | **Värmevatten** | från tankens botten → backventil → smutsfilter (0,5 mm) → kondensor → laddventil → tankens topp eller mitt |

 - **Luftavskiljarna** sitter nära plattvärmeväxlarna, där vätskan är som varmast. Varje krets har också sin pump.
 - **Expansionskärlet** ansluts på pumpens sugsida. Båda kärlen sitter kvar på väggen.
 - **Köldbärarpumpen** är den gamla värmepumpens egen. Lämna dess plats tom med två avstängningsventiler fram till del 11. Den nya värmebärarpumpen (ALPHA2 GO) får **inte** användas för köldbärare.
6. **Förbered för frikyla** på röret som kommer från marken: två T-rör och tre handventiler. V1 är den raka vägen och förblir **öppen**. V2 och V3 är **stängda och pluggade**. Märk spakarna: "Stäng aldrig V1 medan V2 är stängd".
7. **Laddventil (Tonhe):** i vila ska den peka mot **tankens mitt**. När dess relä drar vrider den till tankens topp.
8. **Utedelens ventil (ESBE):** motorn sitter ovanför ventilen, skyddad från droppande vatten.
9. **All avluftning och allt överlopp ska ledas utomhus eller in i propanlådan**, aldrig ut i rummet. Om en platta spricker följer propan med vattnet.
 - Luftavskiljare: led tillbaka deras avluftning genom de två små skottkopplingarna i taket.
 - Säkerhetsventiler (köldbärare 3 bar, värme 2,5–3 bar): led utloppen utomhus.
 - Byt gamla automatiska avluftare på dessa kretsar i huset mot manuella.
10. **Provtryck med vatten vid 4,5 bar(g) i 30 minuter.** Plugga säkerhetsventilerna och stäng av expansionskärlen **och tanken**, som oftast bara är märkt för 3 bar. Tappa sedan av och sätt tillbaka säkerhetsventilerna.
11. Isolera köldbärarsidan med 19 mm cellgummi, limmat i varje skarv, även inne i propanlådan. Värmesidan får 13 mm.

**Stoppunkt:** 4,5 bar(g) höll i 30 minuter, och skottkopplingarna klarar ett rökprov med fläkten igång.

---

## Del 7: Ackumulatortanken, radiatorsidan och poolen

Modul 3, i rummet intill. Ackumulatortanken rymmer 500–700 liter värmevatten. Tappvattnet värms i en växlare inuti den.

**Kontrollera en begagnad tank innan du köper den**

- [ ] Märkt för minst 90 °C och 3 bar på värmesidan, och 9–10 bar på tappvattensidan.
- [ ] Går genom dörrarna utan sin isolering och kan resas under takhöjden.
- [ ] Har anslutningar överst, i mitten och nederst, en låg muff för elpatronen och tre dykfickor.
- [ ] Ingen rost eller fuktig isolering vid svetsarna.

**Anslut den**

1. Ställ upp den på ett golv som bär den: cirka 600 kg full för 500 liter, cirka 830 kg för 700 liter.
2. Tre 28 mm-rör till värmepumpen, isolerade med 20 mm:

 | Tank | Går till |
 |---|---|
 | Topp | laddventilen, varmvattensidan |
 | Mitt | laddventilen, värmesidan (viloläge) |
 | Botten | retur till värmepumpen, genom en **backventil** med pilen mot värmepumpen |

3. **Radiatorsidan, intill tanken:** tankens mitt → shunt → pump → poolventil → radiatorer eller pool. Returen går till tankens botten, med en gren till shunten.
 - Poolventilen i vila = **radiatorer**.
 - De befintliga poolrören återanvänds.
 - Shunten och pumpen återanvänds från den gamla värmepumpen om de passar, så de kommer i del 11. Sätt avstängningsventiler på båda sidor om deras platser redan nu.
4. **Tappvatten:** kallt in genom en **säkerhetsventil på 9 bar**. Varmt ut genom **blandningsventilen, inställd på 55–58 °C**. Tanken kan nå 75 °C, och det skållar.
5. **Värmesidans säkerhetsventil, 2,5–3 bar**, utan avstängningsventil mellan den och tanken. Utloppet utomhus (del 6, steg 9).
6. **Expansionskärl, cirka 80 liter.** Förtryck = höjden i meter från kärlet till den högsta radiatorn ÷ 10, plus 0,3 bar. Exempel: 6 m ger 0,9 bar. Ställ in det medan kärlet är tomt på vatten.
7. **Elpatron, 3 × 2 kW,** i den låga muffen. Egen termostat på 75–80 °C och ett överhettningsskydd på cirka 90 °C med manuell återställning. **Slå aldrig på den i en tom tank.**
8. Givare i dykfickorna: topp, mitt, botten, och en på röret efter shunten.
9. **Vid poolväxlaren:** flödesvakt på poolsidan, en givare på poolvatten in, en på värmevatten ut.

**Stoppunkt:** tappvattensidan är tät vid husets tryck. De nya rören höll 4,5 bar(g) med tanken avstängd. Därefter höll tanken och rören tillsammans tankens eget märktryck.

---

## Del 8: Utedelen

Modul 5: batteriet och fläkten från en gammal luftvärmepump, cirka 4 m från huset.

1. **Låt tömma ut det gamla köldmediet innan något kapas.** Det måste göras av en certifierad tekniker. Detsamma gäller den gamla värmepumpen om den skrotas.
2. Kapa bort den gamla kompressorn, fyrvägsventilen och expansionsdelarna. Behåll batteriet och fläkten.
3. Spola batteriet med lösningsmedel och sedan vatten, tills ingen olja kommer ut.
4. Koppla batteriets alla slingor parallellt, inte efter varandra.
5. Kör vatten genom det med **1,9 m³/h** och mät tryckfallet. Köldbärarpumpen måste klara det utöver borrhålsslingan.
6. Ställ det på sitt stativ, en bit från frånluftens mynning. Låt smältvattnet rinna undan.
7. Två isolerade rör, 28 mm koppar eller PEM 32, 0,3–0,4 m ner i marken. En avstängningsventil på varje, ett smutsfilter före batteriet, en avluftare i högsta punkten och en avtappning i lägsta.
8. Det ansluts **efter** förångaren, på vägen tillbaka till marken.
9. Lufttemperaturgivare i skugga, en bit från batteriets egen luft.
10. **Fläkt:** kabel W29 från relä K5 i skåpet, via en låsbar brytare bredvid utedelen. Om fläkten inte kan gå utan sitt gamla kretskort, byt den mot en vanlig 230 V-fläkt.

**Stoppunkt:** renspolat, tätt vid 4,5 bar(g) med vatten, och **tömt och renblåst** om det kan frysa innan det får köldbärare.

---

## Del 9: Elskåpet och kablarna

Modul 4. Följ [ritningarna](wiring/README.md), blad för blad. **Orange streckad text där betyder "kontrollera på själva delen".** Arbeta med matningen frånslagen i husets elcentral fram till del 10.

**Skåpet**

1. Ta upp hålet för omriktarens kylflänsar i montageplåten och bakväggen, enligt Inverteks ritning. ⛔ Lucka 11.
2. Skruva fast mellanväggen av metall: 400 V-halvan till vänster, 24 V-halvan till höger.
3. Placera delarna:

 | | 400 V-halvan | 24 V-halvan |
 |---|---|---|
 | Överst | omriktare | NORVI, SEC611, SP02 |
 | Mitten | brytare, på två skenor | nätaggregat, säkringar, relä KR |
 | Nederst | K1, KF, K2a–c, plintar, jordskena | signalplintar |

4. Häng skåpet på vänster vägg, **150 mm ut från väggen** så att luften kan stiga bakom flänsarna. Underkanten måste vara **ovanför propanlådans överkant** (cirka 38 mm). Aldrig lägre.
5. Montera den lilla fläkten under flänsarna, blåsande uppåt.
6. Sätt på det genomskinliga skyddet över 400 V-halvan när kopplingen är klar.

**Jord först**

7. Dra en jordledare från jordskenan till varje metalldel i [jordningstabellen](electrical-wiring-plan.md#jordning-och-potentialutjämning). Skrapa bort färgen under varje kabelsko.
8. Matningen har en extra jordledare på 2,5 mm². Båda går till jordskenan.

**Sedan kablarna**

9. Arbeta i den här ordningen, ett blad i taget, och bocka av varje kabelnummer i båda ändar:
 - Blad 1: 400 V och 230 V.
 - Blad 2: de tre säkerhetskretsarna.
 - Blad 3 och 4: styrning, ventiler och givare.
10. Märk båda ändarna av varje kabel **innan** du drar den.
11. **In i propanlådan:** varje kabel i en obruten längd, genom sin egen täta förskruvning i kabelplåten. Täta kabelmanteln i skåpänden med krympslang med lim. Fäst kablarna var 300 mm, en bit från hetgasröret.
12. Håll 400 V-, 230 V- och motorkablar minst 100 mm från signalkablar.
13. **Motorkabel:** kläm skärmen hela vägen runt i båda ändar. Stäng kompressorns kopplingslåda med dess packning. **Lämna de tre motorledarna lösa och isolerade vid omriktaren** fram till del 14.
14. **Kompressorns ledare U, V och W måste till rätt plintar.** Den här kompressorn får aldrig gå baklänges†. Följ ritningen i kompressorns lock, inte ledarnas färger.
15. **Propansensor:** mitt på den främre golvskenan, 2–5 cm över golvet, öppningen åt sidan eller nedåt, inte i strålen från friskluftskanalen. Montera den efter all lödning.
16. Fläkten: flytta den från uttaget till sin kabel (W06).
17. Nödstopp: där du når det från dörren.

**Stoppunkt:** varje kabelnummer är avbockat i båda ändar, varje ledare håller när du drar i den, och ingen skarv eller plint finns inne i propanlådan.

---

## Del 10: Prova allt utan propan

Kretsen håller 10 bar(g) kvävgas. Motorledarna är fortfarande lösa vid omriktaren.

⛔ Lucka 1: de här proven behöver ESP32-programmet. Utöver reglerna i elplanen behöver det ett **serviceläge** för delarna 12–13: fläkten alltid på, expansionsventilen hållen öppen, kompressorstart spärrad och larmet för "lågt stilleståndstryck" pausat.

**Jord och isolation (börja med strömmen av)**

1. Från varje metalldel till jordskenan: **under 1 Ω**. Skriv upp det.
2. Isolationsprov av 400 V-kretsarna, med omriktaren **bortkopplad**. Prova aldrig kompressorn medan kretsen står under vakuum†.
3. Därefter, med strömmen på, jordslingan vid omriktarens plintar: **under cirka 1,4 Ω**. Är den högre behöver kompressorgruppen en jordfelsbrytare trots allt.

**Bara 24 V (brytarna F1 och F2 från)**

4. Säkerhetskretsen: K1 ska vara dragen. Sedan, en i taget, tryck på nödstoppet och lossa ledaren till HP-pressostaten, LP-pressostaten och termostaten, vid plintarna i skåpet. **Varje gång ska K1 falla och fläkten starta.**
5. Slå ifrån ESP32:an. Fläkten ska starta.
6. Ställ 5 V-aggregatet så att propansensorn får **5,05 V**. Med värmaren på ska det hålla sig mellan 4,95 och 5,10 V.

**Ventilationen igen, nu med allt i lådan**

7. Fläkten av: flödesvakten ska säga "ingen luft".
8. Fläkten på: mät igen. Du behöver 332 m³/h eller mer, och målet är 365 m³/h.
9. Blockera friskluften, sedan frånluften. Varje gång ska fläktprovet underkännas, ge larm och spärra kompressorn.
10. Rök vid varje kabelförskruvning, skottkoppling och panel. Den ska dras in.

**Propansensor**

11. Den ska visa nära 0 %. Släpp ut lite gas ur en **otänd** tändare intill den. Fläkten ska starta, kompressorn ska spärras och Home Assistant ska skicka larmet.
12. Dra ur dess säkring. Larmet ska komma inom 5 sekunder, och fläkten ska fortsätta gå tills sensorn är tillbaka.

**Ventiler, pumpar, elpatron**

13. Laddventil och poolventil: fullt varv på cirka 5 sekunder. Bryt matningen till relämodulen: de ska gå till **tankens mitt** och **radiatorer**.
14. Expansionsventil: kör den öppen och stängd och hör att den stegar. Bryt 24 V: superkondensatorn ska stänga den.
15. Shunt: värm dess givare över 60 °C. Den ska stänga och ge larm.
16. Elpatronens reläer K2a–c: drar på kommando och faller inom 2 minuter när kommandot upphör. **Håll F2 från tills tanken är full.**
17. ALPHA2 GO: ställ om den till extern PWM-styrning en gång, i appen Grundfos GO.
18. Alla värden syns i Home Assistant: omriktare, SEC611 och temperaturer.
19. Testknapparna på Q2 och F3.

**Stoppunkt:** varje rad ovan fungerar. Hoppa inte över någon för att "det går nog bra": från och med del 13 är det de här som skyddar dig.

---

## Del 11: Byt över från den gamla värmepumpen

Efter det här steget går den gamla värmepumpen inte längre, eftersom dess köldbärarpump, och kanske dess värmebärarpump och shunt, flyttas till den nya enheten. Gör det när huset inte behöver värme, och ha reservkopplingar redo.

**Dagen före**

1. Skriv upp den gamla värmepumpens köldbärartryck och värmetryck, med allt stillastående.
2. Fotografera varje rör och kabel innan du lossar det.
3. Läs köldbärarpumpens märkskylt: minst **1,9 m³/h vid cirka 5–7 m**, och hur varvtalet styrs.

**Tanken först, så att huset får varmvatten**

4. Stäng av den gamla värmepumpen och stäng dess ventiler. Tappa bara av värmesidan.
5. Flytta shunten och värmebärarpumpen till radiatorsidan, om de passar (24 V-motor på shunten).
6. Anslut radiatorer, poolrör, kallvatten och varmvatten till de nya rören.
7. Fyll värmesidan långsamt. Lufta vid tankens topp, vid varje radiator och vid kondensorn. Kallt tryck: cirka 0,3 bar över kärlets förtryck†.
8. Tanken full och avluftad? Slå till F2. **Elpatronen kan nu göra varmvatten och upp till 6 kW värme** medan du gör klart resten.
9. Rengör värmesidans smutsfilter efter ett dygn.

**Sedan köldbäraren**

10. Stäng ventilerna mot marken. Samla upp köldbäraren som rinner ut. Den brinner när den är koncentrerad och får inte hällas i avloppet. Håll eld borta.
11. Flytta köldbärarpumpen och anslut rören från marken.
12. **Mät köldbärarens fryspunkt**: **−17 °C eller kallare**. Att gå efter etiketten är riskabelt, eftersom det krävs 28 *viktprocent*, och 28 *volymprocent* fryser redan nära −14 °C.
13. Fyll och cirkulera genom en hink tills det inte kommer fler bubblor. Gör det först förbi utedelen och sedan genom den. Fyll till det gamla köldbärartrycket.
14. Rengör köldbärarsidans smutsfilter efter ett dygn.

**Kontrollera flödena**

15. Köldbärarpump på full fart: **1,9 m³/h**. Värmebärarpump: **1,4 m³/h**.
16. Lufta igen. Luft i plattvärmeväxlarna gör den första starten svår att tolka.

**Stoppunkt:** huset har varmvatten från elpatronen, båda kretsarna håller trycket ett dygn, smutsfiltren är rena och flödena stämmer.

---

## Del 12: Vakuum

Det här tar ut luft och vatten. Vatten i oljan bildar syra, och det fryser i expansionsventilen.

**Innan du börjar:** lådan bör hålla minst 15 °C†, eftersom vatten kokar bort långsamt i kyla. Slå på serviceläget, med expansionsventilen hållen **öppen**.

LP-pressostaten bryter under 1,5 bar(g), så K1 faller och fläkten går hela tiden. Det är normalt, men det bullrar utomhus, så gör det på dagen. **Kör aldrig kompressorn och gör aldrig isolationsprov under vakuum**: det kan bränna motorn.

1. Släpp ut kvävgasen långsamt, ner till 0 bar(g).
2. Ta ur ventilinsatserna i sug- och vätskeuttagen, med ett insatsverktyg som har egen ventil, så att de kan sättas tillbaka utan att luft kommer in. Anslut pumpen till **båda**, med korta, grova slangar. Sätt vakuummetern på kretsen, inte vid pumpen. Anslut också propanslangen nu, så att den töms samtidigt.
3. Pumpa ner till cirka 1 500 mikron†. Stäng pumpens ventil och släpp in kvävgas till strax över 0 bar(g). Pumpa igen. Det drar med sig fukt.
4. Fortsätt tills mätaren visar **under 250 mikron**. Räkna med flera timmar.
5. **Stigprov:** stäng ventilen mot pumpen och vänta **10 minuter**.

 | Vad mätaren gör | Vad det betyder |
 |---|---|
 | Stannar under 500 mikron† och planar ut | Torrt och tätt. Gå vidare |
 | Stiger och stannar sedan högre upp | Fukt kvar. Pumpa längre |
 | Stiger stadigt utan att stanna | En läcka. Fyll kvävgas och leta upp den |

6. Lämna kretsen under vakuum med pumpens ventil stängd och gå direkt vidare till del 13.

**Stoppunkt:** under 250 mikron, och 10-minutersprovet godkänt.

---

## Del 13: Fyll propanen

**Gränsen är 400 g.** Ventilationen är gjord för det och inte mer. Räkna med 210–430 g, med cirka 320 g som mittvärde.

**Innan flaskan tas in**

- [ ] Alla stoppunkter hittills är godkända, och det gamla ventilationsröret till övervåningen är tätat.
- [ ] Fläkten på i serviceläge, flödesvakten säger "luft", sensorn visar 0 %.
- [ ] Ingen låga, ingen rökning, inget som laddas, inga strömbrytare används nära lådan. Telefoner och elverktyg undan.
- [ ] Dörren till resten av källaren stängd, brandsläckare till hands, läcksökaren på.
- [ ] R290 av köldmediekvalitet. **Aldrig campinggas.**
- [ ] Båda pumparna igång, så att inget vatten kan frysa.

**Lådan måste vara stängd.** Luftflödet stämmer bara med alla paneler på. Led ut slangen vid kanten av frontpanelen och tejpa runt den. Kontrollera att vakten fortfarande säger "luft". Märk ut genomföringen så att du kan stänga den senare.

**De första 300 g, som vätska, med kompressorn av**

1. Flaskan på vågen, vänd så att **vätska** kommer ut (upp och ner om den saknar stigrör). Nollställ vågen.
2. Öppna långsamt. Vätskan går in i **vätskeledningens uttag**. Expansionsventilen är fortfarande öppen, så ingen vätska stängs in mellan två stängda ändar.
3. Stäng vid **300 g**. Själva slangen rymmer cirka 15 g, så räkna med det.
4. Om det stannar tidigt har trycken jämnats ut. Ställ flaskan i ljummet vatten, högst 40 °C†. **Använd aldrig en låga.**
5. Gå över varje fog med läcksökaren: öppna en panel i taget, med fläkten igång.

**Vänta sedan** tills trycket stämmer med temperaturen i lådan (tabellen nedan). Ta ut flaskan utomhus igen så fort du inte fyller.

### Tryck och temperatur för propan

Vid ett visst tryck kokar och kondenserar propan alltid vid samma temperatur. Du behöver den här tabellen under resten av arbetet.

| bar(g) | °C | | bar(g) | °C |
|---|---|---|---|---|
| 1,5 | −19 (LP-pressostat) | | 7,4 | 20 |
| 2,1 | −13 | | 9,8 | 30 |
| 2,4 | −10 | | 11,8 | 37 |
| 2,9 | −6 | | 14,3 | 45 |
| 3,3 | −3 | | 16,1 | 50 |
| 3,7 | 0 | | 18,9 | 57 |
| 4,5 | 5 | | 21,5 | 63 |
| 5,4 | 10 | | 24,9 | 70 |
| 6,3 | 15 | | 27 | 74 (HP-pressostat) |

- **Överhettning** = sugrörets temperatur − temperaturen i tabellen för *sugtrycket*. Mål **5 K** (4–7).
- **Underkylning** = temperaturen i tabellen för *hetgastrycket* − temperaturen på vätskeröret efter kondensorn. Mål **3–5 K**. Mät röret med en klämtermometer under isolering, eftersom konstruktionen inte har någon fast givare där. Led ut dess kabel tillsammans med slangen.
- Exempel: 11,8 bar(g) betyder 37 °C. Om vätskeröret är 33 °C är underkylningen 4 K.

**Stoppunkt:** 300 g i, inga läckor, sensorn på 0 %, och trycket stämmer med temperaturen.

---

## Del 14: Första starten

⛔ Lucka 1 och 2 måste vara lösta före den här delen.

**Förbered**

1. Tankens mitt på cirka **30 °C** (använd elpatronen). Båda pumparna igång och avluftade.
2. Huvudbrytaren från och låst, vänta 10 minuter. Anslut motorledarna U, V och W till omriktaren. Kontrollera dem en gång till mot kompressorns egen ritning.
3. Lägg in motordata i omriktaren. Ställ starten på **30 rps** de första 2 minuterna och högsta varvtalet på **90 rps**.
4. Rummet och kompressorn ska ha normal rumstemperatur. Ingen värmare behövs: propanen samlas i den kallare förångaren, inte i oljan.
5. Kör det veckovisa fläktprovet en gång på kommando och kontrollera att det blir godkänt. Lämna sedan serviceläget. Styrningen tillåter start bara när sensorn är felfri och har visat under 3 % i en minut, och det senaste fläktprovet var godkänt. Normalt står fläkten stilla. **Håll den igång för hand under den här första körningen.**

**De första 10 sekunderna**

6. En person tittar på trycken, en annan står vid nödstoppet.
7. Sugtrycket ska **sjunka** och hetgastrycket ska **stiga**. Om de inte går isär inom cirka 10 sekunder†, eller om det skramlar högt, **stoppa genast**: den kan gå baklänges.

**De första 20 minuterna, på 30 rps**

| Värde | Bör vara cirka | Stoppa om |
|---|---|---|
| Sugtryck | 2,9 bar(g) med köldbärare på 0 °C, högre med varmare köldbärare | sjunker mot 1,5 bar(g) |
| Hetgastryck | 11,8 bar(g) med 35 °C vatten ut | över 25 bar(g) |
| Överhettning | 5 K | under 2 K i 30 sekunder: vätska når kompressorn |
| Hetgas över sin kondenseringstemperatur | minst 10 K | under 10 K efter de första minuterna |
| Hetgastemperatur | 50–60 °C | över 110 °C |
| Köldbärare, in minus ut | upp till 3 K | köldbärare ut under −10 °C |
| Vatten, ut minus in | upp till 5 K | ingen skillnad alls |
| Propansensor | 0 % | 3 % eller mer |

**Fyll på den sista propanen**

8. Vänta 20 minuter på 30 rps med cirka 35 °C vatten. Läs sedan av underkylningen.
9. Under 3 K: fyll på **10–15 g**, vänta minst 10 minuter†, läs av igen.
10. **Fyll dessa portioner som gas, långsamt, i suguttaget**, med flaskan stående. De första 300 g gick in som vätska i vätskeledningen, men när kompressorn går har den ledningen högre tryck än flaskan. Släpp aldrig in vätska i suguttaget. Propan är ett enda ämne, så det går bra att fylla den som gas.
11. Sluta vid **3–5 K** underkylning med stadig överhettning på 5 K, eller vid **400 g totalt**, det som kommer först. Om 400 g inte räcker, stanna. Mer propan kräver först mer uppvisat luftflöde.
12. Stäng flaskan, låt kompressorn suga slangen tom, koppla loss och sätt lock med O-ring på alla uttag. Stäng genomföringen. Flaskan utomhus.

**Stoppunkt:** 20 minuters stadig drift, underkylning 3–5 K, överhettning cirka 5 K, högst 400 g.

---

## Del 15: Finjustering, märkning och logg

1. **Varmvattenkörning.** Laddventilen till tankens topp. Kompressorn går på 65–80 rps till cirka 50 °C i tankens topp, saktar ner till 25–30 rps och stannar vid **57 °C**.
 - Underkylningen ska hålla sig under cirka **10 K**.
 - Hetgasen ska hålla sig under **110 °C**.
 - Är båda för höga är det för mycket propan.
2. **Långsam drift.** Kör på 20–25 rps i en timme. Överhettningen får inte pendla. Kontrollera sedan att oljeboosten kommer: minst 55 rps i 2–3 minuter.
3. **Värmekörning på 8 kW**, cirka 66 rps med köldbärare på 0 °C och vatten på 35 °C. Köldbärarskillnad 3 K, vattenskillnad 5 K. Justera pumparna.
4. **Utedel:** öppnar när luften är minst 3 K varmare än köldbäraren.
5. **Pool:** framledning högst 38 °C. Stoppa poolpumpen: ventilen ska gå tillbaka till radiatorer inom några sekunder.
6. **Tappkranar:** aldrig över 58 °C.
7. **Omriktare:** anteckna dess kylflänstemperatur (P0-21) och skåpets temperatur efter den första långa varmvattenkörningen. Över 40 °C i skåpet kräver en ändring.
8. **Efter ett dygn, en vecka och en månad:** läcksökare på varje fog, fläkten på. Efterdra plintarna en gång, med strömmen av.
9. **Slutlig inställning av luftflödet.** Om fyllningen stannade under 400 g får vakten ställas lägre: 350 g kräver 276 m³/h, cirka 41 Pa, plus 5 % på flödet. Att låta den stå för 400 g är enklare och säkrare.
10. **Skylt på lådan:**

 > **R290 (propan), brandfarligt A3.** Fyllning: ___ g. Högsta tryck: 30 bar(g). Provad ___ bar(g) den ___. Kontrollera att sensorn visar 0 % innan du öppnar. Ingen öppen låga.

11. Spara den här sidan, ritningarna, databladen och loggen tillsammans. Ett foto av varje fog innan den isoleras är värt mycket vid den första reparationen.

### Regelbundna kontroller

| Hur ofta | Vad |
|---|---|
| Varje vecka, av sig själv | Styrningen kör fläkten i 1 minut och kontrollerar luftflödet. Titta på larmet om det blir underkänt |
| Var 6:e månad | Propansensorn med en otänd tändare, kompressorn av. Smutsfilter. Köldbärar- och vattentryck |
| Varje år | Blockera friskluften: starten ska spärras. Nödstopp och jordfelsbrytarnas testknappar. Läcksökare på alla fogar. Köldbärarens fryspunkt. Kylflänsar och utebatteri rena |
| Vår och höst, med frikyla | Vrid ventilerna som [frikylatabellen](frikyla.md#så-kopplas-den-in) visar |

### Provlogg

| Prov | Ska vara | Uppmätt | Datum |
|---|---|---|---|
| Luftflöde, tom låda | 365 m³/h | | |
| Munstyckets storlek | – | | |
| Hållfasthetsprov, utan kompressor | 33 bar(g) | | |
| HP-pressostaten bryter | cirka 27 bar(g) | | |
| Täthetsprov, 24 h (tryck och °C, start och slut) | 30 bar(g) eller som säljaren anger | | |
| Tryckprov av vatten och köldbärare | 4,5 bar(g), 30 min | | |
| Jord, sämsta värdet | under 1 Ω | | |
| Jordslinga vid omriktaren | under 1,4 Ω | | |
| Luftflöde, allt monterat | 332 m³/h eller mer | | |
| Flödesvakten inställd på | cirka 58 Pa | | |
| Köldbärarens fryspunkt | −17 °C eller kallare | | |
| Köldbärarflöde / vattenflöde | 1,9 / 1,4 m³/h | | |
| Vakuum / efter 10 min | under 250 / under 500 mikron | | |
| Propan, totalt | högst 400 g | | |
| Överhettning / underkylning på 30 rps | 5 K / 3–5 K | | |
| Hetgas i slutet av varmvattenkörning | under 110 °C | | |

## Val som gjordes när det här skrevs

Konstruktionsdokumenten lämnade de här punkterna öppna eller sade olika saker. Ändra dem här om du inte håller med.

- **Frånluftskanalen är Ø200**, som i 3D-modellen och stycklistan. README säger fortfarande Ø160 på ett ställe.
- **Säkerhetsventilernas utlopp går utomhus.** Regeln i README och stycklistan är utomhus eller in i lådan, på grund av propan i vattnet efter en plattläcka. Utomhus undviker vatten i lådan.
- **LP-pressostaten och tryckgivarna sätts på efter provet vid 30 bar(g)**, inte bara efter provet vid 33 bar(g). Suggivaren mäter bara till 20 bar.
- **De sista grammen propan går in som gas på sugsidan.** Dimensioneringen beskriver bara vätskefyllning, och den fungerar inte mot en kompressor som går.
- **Ingen vädring i normal drift** (beslutat 26 dec 2026). Fläkten går bara vid larm, fel och tecken på läcka, plus veckoprovet. Under propanfyllningen och den första körningen är den ändå på, eftersom man då arbetar på kretsen.
- **Vakten ställs 5 % över det flöde som krävs**, vilket är cirka 58 Pa.

## Källor till värdena märkta †

- Kompressor: [datablad SCI APB42FAAMT](https://www.hawco.co.uk/product/attachment/APB42FAAMT/42CC_R290_3-Phase_Inverter_Scroll_Compressor_SCI_APB42FAAMT_Datasheet_2024.pdf) (högst 5° lutning, får inte gå baklänges, motorresistans)
- Omriktare: [användarguide Optidrive Coolvert](https://www.invertekdrives.com/downloads/Optidrive%20Coolvert%20User%20Guide%20V2.01.pdf) (10 minuters väntan, motorparametrar, uppvärmning av kompressorn kräver STO)
- Kvävgas vid lödning: [Harris, Nitrogen Purge and Brazing](https://prodcd.harrisproductsgroup.com/en/Resources/Knowledge-Center/Articles/Nitrogen-Purge-and-Brazing): börja på 2–3 kubikfot i timmen, cirka 1–1,5 liter per minut, börja före uppvärmningen, fortsätt tills delen har svalnat, litet hål i ett lock som utlopp. Spolningen före lödning och minuterna efteråt är verkstadspraxis.
- Plattvärmeväxlare: [Danfoss anvisning](https://assets.danfoss.com/documents/560606/AN544828163220en-000101.pdf) (minst 45 % silver, under 800 °C, våt trasa, kvävgas inuti)
- Torkfilter: [datablad Danfoss DML](https://assets.danfoss.com/documents/457812/AI192386435941en-001405.pdf) (pilen i flödesriktningen, 120 °C)
- Expansionsventil: [Sanhuas anvisning för DPF](https://zjshc.com/static/uploads/files/installation_instructions/en/ii-dpf-mu-r1506-electronic-expansion-valve-1435821583.pdf) (motorn av och våt trasa vid lödning, motorn inte nedåt, inom 15°)
- Certifikat: [Naturvårdsverket om de nya f-gasreglerna](https://www.naturvardsverket.se/vagledning-och-stod/kemikalier/fluorerade-vaxthusgaser/overgangsperiod-infor-att-svenska-forordningar-om-f-gas-uppdateras)
- Verkstadspraxis, inte från någon tillverkare av de här delarna: 15 minuter för den öppna kompressorn, steg och hålltider i tryckproven, täthetsprov i 24 timmar, gränserna 1 500 och 500 mikron, 40 °C för flaskan, 10 sekunder vid första starten.
- Propantabellen: beräknad med CoolProp.
