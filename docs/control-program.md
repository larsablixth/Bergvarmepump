# Styrprogrammet

Skrivet 27 dec 2026. Programmet ligger i [`firmware/`](../firmware) och körs i ESP32:an i elskåpet. Det bygger på [ESPHome](control-software.md).

**Läge: bara testat på en simulerad värmepump.** Det har aldrig körts på det riktiga kortet eller med en riktig omriktare, ventil eller sensor. Avsnittet "Kontrollera på bänken" listar det som måste bekräftas innan det får styra kompressorn.

## Vad det gör

**Propan, den viktigaste delen**

- Kompressorn får bara starta när propansensorn har svarat utan fel och visat mindre än 3 % LFL i 60 sekunder, och fläkttestet är yngre än 8 dagar.
- Vid 10 % LFL stannar kompressorn, fläkten startar och allt låses tills du trycker på *Reset alarms*. En omstart tar inte bort larmet.
- En sensor som är tyst i 5 sekunder eller rapporterar fel räknas som en läcka: kompressorn av, fläkten på. Det släpper av sig självt efter 60 bra sekunder, men låser om det händer tre gånger på 24 timmar.
- Från 3 % LFL går fläkten tills lådan har varit ren i 10 minuter. Ett spår som varar mer än 15 minuter, eller kommer tillbaka en tredje gång på 24 timmar, behandlas som en läcka.
- Ett snabbt tryckfall, eller för lågt tryck för temperaturen, startar också fläkten och låser.
- En gång i veckan går fläkten i 1 minut. Luftflödesvakten måste säga "ingen luft" före testet och "luft" under det.

**Värme**

- Ordning: varmvatten, sedan huset, sedan poolen.
- Varmvatten: startar vid 50 °C i tankens topp och stoppar vid 57 °C.
- Huset: värmekurvan bestämmer radiatorernas temperatur efter utetemperaturen. Kompressorns varvtal följer hur kall tankens mitt är och hur länge den har varit för kall.
- Kompressorn går i minst 15 minuter och vilar i minst 10. Efter ett långt stopp börjar den med 2 minuter på lägsta varvtal. Efter 2 timmar på lågt varvtal går den 3 minuter fortare, för att få tillbaka oljan.
- Den saktar ner innan en tryck- eller temperaturgräns nås, och stannar om det inte hjälper. Tre sådana stopp på 24 timmar låser den.
- Elpatronen: överskottssol upp till 75 °C, reserv om kompressorn har varit blockerad i 30 minuter, och hjälp i den kallaste kylan.
- Energistyrningen ser värmepumpen som en Shelly med fem brytare: 0–2 är elpatronens steg, 3 är poolen och 4 är poolen över sitt mål. En begäran som inte upprepas upphör efter 2 minuter.

**Serviceläget** stoppar kompressorn, kör fläkten och håller expansionsventilen öppen, för vakuum och fyllning. Det ligger kvar efter en omstart. Fläkttestet kan inte köras i serviceläget eller medan *Run leak fan* är på. **När du slår av serviceläget kan kompressorn starta av sig själv**, så slå av House heating, Hot water och Pool heating först.

## Inställningar du ser i Home Assistant

| Inställning | Startvärde | Vad den gör |
| --- | --- | --- |
| Radiators at +10, 0, -10, -20 | 28, 33, 39, 45 °C | Värmekurvan. **Det här är gissningar.** Ta de riktiga från den gamla värmepumpen |
| Warmer or colder | 0 | Flyttar hela kurvan upp eller ner |
| No heating above | 15 °C | Utetemperaturens medelvärde över ett dygn |
| Hot water start, stop | 50, 57 °C | Tankens topp |
| Solar heat stop | 75 °C | Hur varm solen får göra tanken |
| House heating, Hot water, Pool heating, Cooling | på, på, på, av | Slår på eller av varje del |
| Heat tank to 65 once | av | Efter en lång bortavaro |
| Test run speed | 0 | Fast varvtal i högst 2 timmar, för första starten |

Sidan visar också *Status*, *Alarm text* och alla temperaturer. Den fungerar i en webbläsare på hemnätet utan Home Assistant.

## Vad som är testat

- **32 av 32 tester går igenom på den simulerade värmepumpen.** De täcker läckor, en tyst sensor, en blockerad fläkt, en öppnad säkerhetskedja, en utlöst omriktare, saknade sensorer, en ventil som fastnat, kall köldbärare, varmvatten, pool, sol och serviceläge.
- **Två simulerade veckor med växlande väder:** rummet höll 21,2–22,6 °C och tankens topp gick aldrig under 43,8 °C. 39 starter, kortaste gångtid 35 minuter, inga larm. Simuleringen är förenklad, så den visar att reglerna fungerar ihop, inte vad huset kommer att dra.
- **ESPHome godkänner hela konfigurationen.** En förenklad version utan kopplingen till Home Assistant, uppdateringar över nätverket och webbsidan har byggts för ESP32. Den fullständiga versionen gick inte att bygga här, eftersom den här molndatorn inte får ladda ner en av delarna. ESPHome i Home Assistant bygger den första gången du installerar.
- **ESPHome-delen kördes i 12 minuter på en dator** med påhittade mätvärden: först fläkttestet, sedan pumparna och en minut senare kompressorn, med rätt startkommando på omriktarens ledning.

Testerna hittar fel i reglerna. De kan inte hitta en felkopplad kabel, en fel adress eller en sensor som beter sig annorlunda än manualen säger.

## De två säkerhetsreläerna måste sitta direkt på ESP32:an

Ett relä på ett I2C-kort ligger kvar i sitt senaste läge om ESP32:an dör. Om driftreläet KR eller fläktreläet KF satt på ett sådant kort kunde kompressorn fortsätta gå utan att någon övervakar. NORVI AE02 har en del av sina utgångar på ett sådant kort, och det har även relämodulen med 16 kanaler.

Programmet är därför skrivet för **NORVI AE01-R**, som har sex reläer. KR, KF och de tre elpatronsreläerna sitter där, och ventiler, pumpar och fläktar på relämodulen. AE01-R har inga analoga ingångar, så ett litet ADS1115-kort behövs för hetgasens tryck och temperatur. Bara ett av de sex relästiften är bekräftat i NORVI:s egna dokument, så kontrollera dem på bänken.

## Kontrollera på bänken

Inget av det här kräver propan eller 400 V. Rader märkta `CHECK` i [`heatpump.yaml`](../firmware/heatpump.yaml) hör hit.

1. **Slå ut programmet:** håll ESP32:an i reset. KR måste öppna och fläkten måste starta. Gör detta först.
2. Varje relä: klickar rätt relä, och är det av efter en omstart?
3. Propansensorn på sin egen port: dra ur den och kontrollera att KR öppnar inom ungefär 6 sekunder.
4. Omriktaren: adress, start, stopp och varvtal. Dra ur Modbus-kabeln och kontrollera att omriktaren stannar av sig själv (P6-04, P6-05). Kontrollera också åt vilket håll dess felrelä fungerar.
5. Ventilstyrningen SEC611: om registernumren är förskjutna med ett, att serviceläget öppnar ventilen och **att ventilen går tillbaka till automatik efteråt**.
6. Pumpsignalerna: varje pump måste följa varvtalet och stanna när den ska.
7. Temperatursensorerna: fyll i varje sensors adress, och vilken typ av hetgassensor som köptes.
8. Namnen på pool- och rumssensorerna i Home Assistant.

## Installera

1. Installera tillägget ESPHome i Home Assistant, version 2026.12.2.
2. Kopiera mappen `firmware` till tilläggets mapp. Kopiera `secrets.example.yaml` till `secrets.yaml` och fyll i Wi-Fi och lösenord.
3. Första installationen går via USB-kabel. Senare går det över nätverket. Programmet stoppar då kompressorn och startar fläkten före uppdateringen.

För att köra testerna på en dator: `make -C firmware/tests`.

## Finns inte med än

- Frikyla är skriven och testad i simuleringen men avstängd, eftersom kylslingan inte är byggd.
- Ingen sensor mäter luften i propanlådan. Kontrollen vid stillestånd använder den kallaste rörsensorn i stället, så en långsam läcka hittas senare än med en luftsensor.
- Vid varmvatten saktar kompressorn ner när vattnet ut från kondensorn når 58 °C, inte när tankens topp når 50 °C som först var tänkt. I simuleringen nådde den första planen aldrig 57 °C.
