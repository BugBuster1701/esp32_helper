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
