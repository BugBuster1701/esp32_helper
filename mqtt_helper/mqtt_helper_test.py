import machine
import binascii
from time import sleep
from mqtt_helper import MQTTHelper
from wlan_helper import WLANHelper # aus wlan_helper.py importieren, siehe Verzeichnisstruktur

SSID = 'FRITZ!Box 7590' # Deine SSID hier eintragen
PASS = '12345678909876' # Dein Passwort hier eintragen
HOSTNAME = 'esp32-test' # Hostname hier eintragen

# MQTT
mqtt_server = '192.168.2.200' # IP des MQTT-Brokers hier eintragen
mqtt_port   = 1883   # Port des MQTT-Brokers hier eintragen
mqtt_user   = 'mqtt' # Benutzername des MQTT-Brokers hier eintragen
mqtt_passw  = 'mqtt' # Passwort des MQTT-Brokers hier eintragen
client_id   = binascii.hexlify(machine.unique_id())
topic_pub   = 'esp32-Sensor/' # Dein Topic + Text später
QOS = 1

mywlan = WLANHelper(SSID, PASS, HOSTNAME)
mywlan.wlan_connect()
print("MAC-Adresse:", mywlan.mac_address)
print("Netzwerk-Konfiguration:", mywlan.network_config)


my_mqtt = MQTTHelper(mqtt_server, mqtt_port, mqtt_user, mqtt_passw, client_id, topic_pub)
my_mqtt.mqtt_connect()

print("Publishing: ", 'Online')
my_mqtt.mqtt_publish(topic_pub + 'Status', 'Online', False, QOS)
sleep(1)
print("Publishing: ", 'Offline')
my_mqtt.mqtt_publish(topic_pub + 'Status', 'Offline', False, QOS)
sleep(1)

my_mqtt.mqtt_disconnect()
sleep(1)
mywlan.wlan_disconnect()
print("WLAN-Verbindung getrennt.")
