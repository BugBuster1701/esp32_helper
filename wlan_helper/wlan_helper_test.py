
from wlan_helper import WLANHelper

SSID = 'FRITZ!Box 7590' # Deine SSID hier eintragen
PASS = '12345678909876' # Dein Passwort hier eintragen
HOSTNAME = 'esp32-test' # Hostname hier eintragen

mywlan = WLANHelper(SSID, PASS, HOSTNAME)
mywlan.wlan_connect()
print("MAC-Adresse:", mywlan.mac_address)
print("Netzwerk-Konfiguration:", mywlan.network_config)
mywlan.wlan_disconnect()
print("WLAN-Verbindung getrennt.")
