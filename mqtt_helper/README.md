# MQTTHelper
Klasse benötigt WLANHelper Klasse für die WLAN Verbindung (siehe Parallelverzeichnis) und Datei `umqttsimple.py` für die Klasse MQTTClient (mitgeliefert).

# Methoden
## mqtt_connect()
Baut Verbindung zum Broker auf.

Lehnt der Broker die Anmeldung ab (z.B. bei falschem Passwort), wird ein `OSError` ausgelöst. Bei Netzwerkfehlern beim Verbinden, Senden oder Empfangen startet der ESP32 nach 5 Sekunden neu.

## mqtt_publish()
Sendet Nachrichten zum Broker. Parameter sind der Topic, z.b. `topic_pub + 'Status'` und den Text.

## mqtt_disconnect()
Trennt Verbindung von Broker.

## Subscribe
- mqtt_set_callback()
- mqtt_subscribe()
Es auch ein Subscribe möglich, um Meldungen vom Broker zu empfangen. (über Callback Funktion)
Näheres dazu ist [hier beschrieben](https://randomnerdtutorials.com/micropython-mqtt-esp32-esp8266/)
Ist im Test Beispiel nicht benutzt.
