# Forumsinlägg

Texten som postades för att be om synpunkter. Kopiera från rubriken och nedåt.

---

**Rubrik:** Bygger egen 8 kW bergvärmepump med R290 (propan) och inverter-scroll. Synpunkter önskas innan jag köper delar

---

Hej!

Jag planerar att bygga en egen bergvärmepump som ska ersätta min gamla värmepump på befintligt borrhål. Konstruktion, beräkningar och 3D-modell finns i en första version, men inget är köpt eller byggt. Innan jag beställer vill jag gärna ha synpunkter från er som har erfarenhet av kyl, propan, frekvensstyrda kompressorer eller egenbyggen. Kritik är välkommen, hellre nu än efter lödningen.

Allt underlag ligger öppet på GitHub: https://github.com/larsablixth/Bergvarmepump
- Projektbeskrivning, 5 sidor (PDF): https://github.com/larsablixth/Bergvarmepump/blob/main/projektbeskrivning.pdf
- Bild av hela anläggningen: https://raw.githubusercontent.com/larsablixth/Bergvarmepump/main/images/plant-overview-sv.png
- Stycklista, dimensionering, byggbeskrivning, elplan, kopplingsscheman och styrprogram finns i repot.

Här är det viktigaste i korthet.

**I korthet**
- Cirka 8 kW, köldbärare/vatten, varvtalsstyrd. 400 V 3-fas.
- R290, beräknad fyllning 210–430 g, tak 400 g, ingen vätskebehållare.
- Kompressor ME-SCI **APB42FAAMT** (BLDC-scroll 42 cc) på en Invertek **Optidrive Coolvert**.
- Danfoss mikroplatte-VVX: kondensor **H62L-CZ** 30 plattor, förångare **H39L-EZU** 36 plattor.
- Expansionsventil Sanhua **DPF 2.0C** med egen överhettningsregulator Sanhua **SEC611-R6**.
- Hårdlödd krets utan kulventiler, byggd i sex moduler som var för sig går att serva eller byta.
- Värmen går till en **ackumulatortank** på 500–700 L med tappvattenväxlare, och därifrån till radiatorer och pool. Frikyla från borrhålet på sommaren som tillval.
- Utedelen från en gammal luftvärmepump **förvärmer köldbäraren** när det är milt ute, främst höst och vår. Då sparas borrhålets värme till de kalla veckorna, när den behövs bäst. Den hjälper också när poolen värms upp i början av säsongen, då det behövs mycket värme.
- Styrning: ESP32 (NORVI) med ESPHome för värmekurva, varvtal och larm, kopplad till Home Assistant.
- Beräknad COP (kompressor + omriktare): cirka 4,5 vid B0/W35, 3,2 vid B0/W45, 2,2–2,4 vid B0/W55.
- Kostnad cirka 96 000 kr ± 6 000 kr (utan verktyg och ramar).

**Säkerhet med propan**
- Hela propankretsen sitter i en tät låda (0,43 m³) med undertryck och inga tändkällor. All el sitter i ett skåp utanför.
- Lådan töms av en **ejektor**: en vanlig fläkt utomhus blåser genom ett munstycke och suger lådans luft ut i det fria, så att fläkten aldrig rör propanen. Flödet (cirka 365 m³/h för 400 g) ska bevisas på tom låda innan någon propan fylls på.
- **Propansensor** (Winsen ZRT510E-R290, infraröd) lågt inne i lådan stoppar kompressorn och startar fläkten. Snabbt tryckfall, för lågt stilleståndstryck och LP-utlösning gör samma sak.
- HP, LP och hetgastermostat sitter hårdkopplade på huvudkontaktorns spole. Kompressorn får bara startlov medan propansensorn är frisk, och fläkten går av sig själv vid krasch eller strömbortfall i styrningen. En flödesvakt bevisar fläktens flöde vid ett veckoprov och vid varje larm.

**Frågor där jag gärna vill ha hjälp**

1. **Säkerheten:** ejektor med vanlig fläkt, en propansensor utan Ex-certifikat inne i lådan, plus läckagetecken från tryck och temperatur. Ser ni hål i det? Skulle ni ändå välja en ATEX-fläkt?
2. **APB42FAAMT på Coolvert:** har någon kört en BLDC-scroll från SCI (eller liknande) på en Coolvert eller annan omriktare? Var hittar man motordata som mot-EMK och Ld/Lq?
3. **Sanhua DPF + SEC611:** erfarenheter, och finns det en svensk eller nordisk återförsäljare som kan leverera R290-versionen med PED/CE-papper?
4. **Täta, R290-godkända HP- och LP-pressostater:** vilka artikelnummer använder ni?
5. **Oljeretur vid låga varv:** räcker 5/8" sugledning med fall mot kompressorn och en oljeboost varannan timme vid 15–20 rps?
6. **Fyllningen 210–430 g:** låter det rimligt med två mikroplatte-VVX och kort vätskeledning? Var brukar sådana här kretsar hamna?
7. **Varmvatten via ackumulatortank:** laddning upp till cirka 57 °C med sänkt varvtal på slutet, för att hålla hetgasen under 120 °C. Hur gör ni, och hur kopplar ni tanken (topp och mitt)?
8. **Utedel som förvärmare för köldbäraren:** har någon gjort det med en gammal luftvärmepumps utedel? Vad finns att tänka på?
9. **Certifikat:** vad gäller för den som fyller propan i sin egen värmepump hemma, enligt de nya EU-reglerna?
10. **Spara borrhålet till de kalla veckorna:** mina loggdata tyder på att hur mycket värme som tagits ur borrhålet månaderna före en köldknäpp bara ändrar köldbärartemperaturen med under 0,1 °C. Det som begränsar verkar vara hur snabbt hålet ger värme under en kall vecka, inte hur mycket som finns kvar. Har ni mätt något liknande på era borrhål? Gör det någon skillnad att avlasta borrhålet på hösten?
11. **Inköp:** var köper en privatperson R290 i kylkvalitet och Danfoss mikroplatte-VVX i Sverige?

Elscheman, beräkningar och styrprogram finns i repot ovan. 3D-modellen (STEP) delar jag gärna med den som vill titta närmare. Synpunkter tar jag gärna här i tråden eller som issue på GitHub.

Tack på förhand!
