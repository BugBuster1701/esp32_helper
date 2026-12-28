# WLANHelper

Klasse bekommt SSID und Passwort vom WLAN sowie Hostname den der ESP32 im WLAN bekommen soll und baut die Verbindung auf.

Dabei wird zu erst nach verfügbaren WLAN-Netzen gesucht und nur Access Points mit exakt passender SSID berücksichtigt. Die Verbindung wird dann mit dem stärksten Access Point aufgebaut.

Sinnvoll wenn es z.B. neben dem WLAN Router noch Repeater gibt.

Die eigene IP Adresse wird über DHCP ausgehandelt.

Kommt innerhalb von 30 Sekunden keine Verbindung zustande (z.B. bei falschem Passwort), wird ein `OSError` ausgelöst. Die Wartezeit lässt sich anpassen, z.B. `wlan_connect(timeout=10)`.

## Methoden
### wlan_connect()
- scannt, wählt unter den Access Points mit exakt passender SSID den mit dem höchsten RSSI und verbindet gezielt mit dessen BSSID. 
- Ergebnisse stehen danach in Attributen (`mac_address`, `network_config`, `rssi`, `access_point`, `available_networks`), `wlan_connect()` gibt nichts zurück.
- Wird die SSID nicht gefunden oder kommt innerhalb von `timeout` Sekunden (Standard 30) keine Verbindung zustande, wirft sie `OSError`. Nach einem Timeout ist das WLAN-Interface deaktiviert.
- Der Ländercode ist fest auf `DE` gesetzt.

### wlan_strongest_ap()
WLAN Scan, SSID-Filter und Auswahl des stärksten Access Points, Rückgabe ist dit RSSI.
Das Interface muss dafür aktiv sein. Wird automatisch aufgerufen von `wlan_connect()`.

### wlan_disconnect()
WLAN trennen und deaktivieren.
