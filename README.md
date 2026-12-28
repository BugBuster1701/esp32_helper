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
