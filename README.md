# ESP32 Helper
ESP32 Helper Klassen in MicroPython für unterschiedliche Dinge

Siehe dazu in den Unterverzeichnissen.

## WLANHelper
Klasse bekommt SSID und Passwort vom WLAN sowie Hostname den der ESP32 im WLAN bekommen soll und baut die Verbindung auf.

Dabei wird zu erst nach verfügbaren WLAN-Netzen gesucht und nur Access Points mit exakt passender SSID berücksichtigt. Die Verbindung wird dann mit dem stärksten Access Point aufgebaut.

Sinnvoll wenn es z.B. neben dem WLAN Router noch Repeater gibt.

Die eigene IP Adresse wird über DHCP ausgehandelt.

Kommt innerhalb von 30 Sekunden keine Verbindung zustande (z.B. bei falschem Passwort), wird ein `OSError` ausgelöst. Die Wartezeit lässt sich anpassen, z.B. `wlan_connect(timeout=10)`.

Nutzung siehe Datei `wlan_helper_test.py`

Details siehe [WLANHelper Readme](./wlan_helper/README.md)

## MQTTHelper
Klasse bekommt Adresse, Port, Benutzer und Passwort des MQTT-Brokers sowie eine Client-ID und kann damit Nachrichten senden und Topics abonnieren.

Die WLAN Verbindung muss vorher stehen, z.B. über `WLANHelper`. Zusätzlich wird die mitgelieferte Datei `umqttsimple.py` benötigt.

Lehnt der Broker die Anmeldung ab (z.B. bei falschem Passwort), wird ein `OSError` ausgelöst. Bei Netzwerkfehlern beim Verbinden, Senden oder Empfangen startet der ESP32 nach 5 Sekunden neu.

Nutzung siehe Datei `mqtt_helper_test.py`

Details siehe [MQTTHelper Readme](./mqtt_helper/README.md)

## RTCStore
Klasse speichert Temperatur und Luftfeuchtigkeit (zwei `float` Werte) im RTC Speicher des ESP32 und lädt sie wieder, z.B. um Messwerte über einen Deep Sleep zu behalten.

Die Werte werden mit `store()` gespeichert und mit `load()` geladen. Wurde noch nichts gespeichert, liefert `load()` `(None, None)`.

Nutzung siehe Datei `rtc_store_struct_test.py`

Details siehe [RTCStore Readme](./RTCStore/README.md)

## MorseCodeGenerator
Klasse gibt einen Text als Morsecode über einen GPIO Pin aus, z.B. auf einer LED.

Beim Anlegen wird der LED Pin angegeben (Standard 22, die interne LED beim Lolin32 Lite). Für LEDs, die bei LOW leuchten, wird zusätzlich die negative Logik aktiviert.

Ausgegeben werden nur die Buchstaben A bis Z und Leerzeichen, alle anderen Zeichen werden übersprungen.

Nutzung siehe Datei `morsecode_generator_led_test.py`

Details siehe [MorseCodeGenerator Readme](./MorseCodeGenerator/README.md)

## MAX17048
Klasse fragt über I2C die Akkuwerte vom Fuel Gauge MAX17048 ab: Zellspannung, Ladezustand in Prozent und ob gerade geladen oder entladen wird.

Beim Anlegen werden die Pins für SDA und SCL angegeben (Standard 12 und 13, RP2040). Antwortet der Sensor nicht, wird ein `ValueError` ausgelöst.

Nutzung siehe Datei `max1704x_test.py`

Details siehe [MAX17048 Readme](./MAX17048/README.md)

## GY21_SHT21
Klasse liest über I2C Temperatur und Luftfeuchtigkeit vom Sensor SHT21 bzw. HTU21 auf dem GY-21 Modul.

Beim Anlegen werden die Pins für SCL und SDA angegeben (Standard 23 und 19, Lolin32 Lite).

`read_temperature()` liefert den Wert in °C, `read_humidity()` den Wert in %.

Ist der Sensor nicht angeschlossen, wird beim Lesen ein `OSError` ausgelöst.

Nutzung siehe Datei `gy21_sht21_temp_rh_test.py`

Details siehe [GY21_SHT21 Readme](./GY21_SHT21/README.md)
