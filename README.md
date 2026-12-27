# ESP32 Helper
ESP32 Helper Klassen in MicroPython für unterschiedliche Dinge

Siehe dazu in den Unterverzeichnissen.

## WLANHelper
Klasse bekommt SSID und Passwort vom WLAN sowie Hostname den der ESP32 im WLAN bekommen soll und baut die Verbindung auf.

Dabei wird zu erst nach verfügbaren WLAN-Netzen gesucht und nur Access Points mit exakt passender SSID berücksichtigt. Die Verbindung wird dann mit dem stärksten Access Point aufgebaut.

Sinnvoll wenn es z.B. neben dem WLAN Router noch Repeater gibt.

Die eigene IP Adresse wird über DHCP ausgehandelt.

Nutzung siehe Datei `wlan_helper_test.py`
