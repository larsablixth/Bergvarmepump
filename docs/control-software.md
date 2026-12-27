# Styrprogram: använd ESPHome

Kontrollerat 26 dec 2026. Programmet skrevs 27 dec 2026, se [Styrprogrammet](control-program.md). Inget har körts på riktig hårdvara än.

**Rekommendation: bygg värmepumpens styrprogram på [ESPHome](https://esphome.io/).** Det är det öppna systemet för ESP32-kort från samma folk som gör Home Assistant. Det innehåller redan de delar som varje styrning behöver, så bara värmepumpens egna regler måste skrivas. Inget färdigt öppet program passar den här värmepumpen.

## Varför ESPHome

- **Det passar delarna som redan är valda.** En testkonfiguration med omriktaren, ventilstyrningen, elmätaren, propansensorn, temperaturkortet DS2482-800, relämodulerna och pumpsignalerna klarade ESPHome 2026.12.2:s egen kontroll. Det fullständiga bygget stannade på en nedladdning som den här molndatorn inte får göra, inte på ett fel i konfigurationen.
- **Du kan sköta det från Home Assistant.** Temperaturer, larm och inställningar dyker upp där av sig själva. Uppdateringar går över nätverket, och värmekurvan ändras med reglage, inte kod.
- **Det fungerar utan Home Assistant.** Reglerna körs i själva ESP32:an. Om Home Assistant ligger nere får huset ändå värme och varmvatten.

## Vad som jämfördes

| Alternativ | Omdöme |
| --- | --- |
| **ESPHome** | **Valt.** Färdigt stöd för varje koppling i elplanen, aktivt (ny version varje månad), gjort för Home Assistant |
| [Valden / OpenHP](https://github.com/openhp/HeatPumpController) och föregångaren [CHPC](https://github.com/gonzho000/chpc) | De färdiga värmepumpsprogram som ligger närmast. Men de beskriver en kompressor med fast varvtal på ett relä, ett eget kretskort och en fast måltemperatur: inget variabelt varvtal, ingen värmekurva, propansensor eller pool. De senaste raderna i ändringsloggarna är från 2021 och 2019 |
| OpenPLC (öppen industristyrning) | Bra för maskiner, men kopplingen till Home Assistant och alla skärmbilder måste byggas separat. Bedömt utifrån allmän kunskap, inte testat |
| Bara automationer i Home Assistant eller Node-RED | Nej. Värmepumpen skulle stanna, eller gå utan övervakning, varje gång Home Assistant startar om |
| Allt från grunden, som energistyrningen | Fungerar, men ger mest kod att skriva och sköta |

## Vad ESPHome ger och vad som har skrivits här

| Del | Varifrån den kommer |
| --- | --- |
| Nätverk, uppdateringar, webbsida, koppling till Home Assistant, loggning | ESPHome, färdigt |
| Prata med omriktaren, SEC611, elmätaren och propansensorn (Modbus) | ESPHome, färdigt. Adressen för varje värde fylls i från manualerna |
| Temperatursensorer, reläer, varvtalssignaler till pumparna, ingångar | ESPHome, färdigt. Stiftnumren fylls i |
| Överhettning (expansionsventilen) | Sanhua SEC611 själv, inte det här programmet |
| Minsta gångtid och stopptid, stopp om Modbus tystnar | Programmet i första hand. Omriktaren Coolvert har egna tidur (P2-10, P2-11) och Modbus-övervakning (P6-04, P6-05) som ett andra lager |
| Värmekurva, gradminuter och kompressorns varvtal | **Skrivet**, testat i simulering |
| Varmvatten, värme och pool: prioritering och ventilföljd | **Skrivet**, testat i simulering |
| Fläktkörning och luftflödeskontroll, startvillkor, propanlarm, läckagetecken, spärr (enligt elplanen) | **Skrivet**, testat i simulering |
| Mjuk kallstart, oljeretur med högre varvtal, sänkt varvtal vid högt tryck eller hög temperatur | **Skrivet**, testat i simulering |
| Elpatronens steg och kopplingen som "ser ut som en Shelly" mot energistyrningen | **Skrivet**, testat i simulering |
| Serviceläge (vakuum, fyllning) | **Skrivet.** SEC611 kan hålla ventilen öppen på kommando (register 40073) |
| Frikyla | **Skrivet**, avstängt tills den byggs |

Den fast kopplade säkerhetskedjan är oförändrad. Den stoppar kompressorn och startar fläkten helt utan program. Enda undantaget är propansensorn, som saknar egen kontakt, så den delen av programmet är viktigast.

## Regler för programmet

1. **Reglerna ligger i en egen koddel** utan någon hårdvara i, så att de kan testas på en dator mot en simulerad värmepump innan den riktiga finns. ESPHome är skalet runt om.
2. **Stäng av ESPHomes automatiska omstart.** Som standard startar det om efter 15 minuter utan Home Assistant eller Wi-Fi. Det skulle stoppa kompressorn i onödan. Sätt `reboot_timeout: 0s` för både `api` och `wifi`.
3. **Alla utgångar börjar frånslagna** efter en omstart: kompressorn av, fläkten går.
4. **Uppdatera bara när kompressorn står still**, eftersom en uppdatering startar om styrningen.
5. **Lås ESPHome-versionen.** Uppdatera ungefär en gång om året, på sommaren, inte varje månad.

## Upptäckt på vägen

- **Propansensorn behöver en egen RS485-port, och kortet har bara en.** Sensorn är låst till 2400 baud och omriktaren kan inte gå under 9600, så de kan inte dela ledning. Ingen NORVI-modell med två portar hittades. Lösningen är ett litet tilläggskort på I2C-bussen (WK2132, till exempel DFRobot DFR0627) bredvid NORVI-kortet. I ESPHome heter det `wk2132_i2c`, och testkonfigurationen med det, på 2400 baud 8N2, klarar kontrollen. Ställ adressomkopplarna på 0x70, som inte krockar med något annat på bussen. Provkör det med sensorn på bänken innan det sätts i elskåpet.
- **Kortet bör vara NORVI AE01-R, inte AE02** som först stod här, eftersom de två säkerhetsreläerna måste sitta direkt på ESP32:an ([varför](control-program.md#de-två-säkerhetsreläerna-måste-sitta-direkt-på-esp32an)). Det har bara Wi-Fi. Det räcker, eftersom värmepumpen går på egen hand om nätverket ligger nere.
- **Alla enheter på den stora Modbus-linjen kan använda 9600 baud, 8N1.** Det är SEC611:s fabriksinställning. Omriktarens fabriksinställning är 115 200, så sätt P6-02 = 0 och P6-03 = 0. Elmätaren måste ställas in likadant.
- **SEC611-R6 har en start/stopp-ingång** (RUN, bara för en spänningslös kontakt), så den lediga KR-kontakten passar. Sätt register 40077 = 1. R290 är köldmedium nummer 8.

## Källor

- [ESPHome Modbus](https://esphome.io/components/modbus_controller/) och [stöd för DS2482](https://esphome.io/components/one_wire/ds248x/)
- [Sanhuas anvisning för SEC611-R6 + SP02](https://cdn.sanhuaeurope.co.uk/new_content/static/uploads/files/installation_instructions/en/ii-sec611-r6-sp02-en-20240423-1737967251.pdf)
- [Coolverts användarguide](https://hiflex.nl/downloads/docu/inv_freq/User_Guide_Optidrive_CoolVert.pdf) (en återförsäljares kopia; jämför med guiden som följer med omriktaren)
