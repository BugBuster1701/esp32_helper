# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Überblick

Sammlung eigenständiger MicroPython-Hilfsklassen für den ESP32. Der Code läuft auf dem Board, nicht unter CPython: Module wie `machine`, `network` und `ubinascii` sowie `time.sleep_ms` gibt es auf dem PC nicht.

## Aufbau

- Jede Klasse liegt in einem eigenen Unterverzeichnis `<name>/` mit der Klasse in `<name>.py` und einem Nutzungsbeispiel in `<name>_test.py`. Ausnahmen sind `RTCStore/` mit `rtc_store_struct.py` und `rtc_store_struct_test.py`, `MorseCodeGenerator/` mit `morsecode_generator_led.py` und `morsecode_generator_led_test.py`, `MAX17048/` mit `max1704x.py` und `max1704x_test.py` sowie `GY21_SHT21/` mit `gy21_sht21_temp_rh.py` und `gy21_sht21_temp_rh_test.py`.
- Die README beschreibt jede Klasse in einem eigenen Abschnitt und verweist für die Nutzung auf die `_test.py`-Datei.
- Die Beispiele importieren flach (`from wlan_helper import WLANHelper`). Klasse und Beispiel müssen auf dem Board also im selben Verzeichnis oder im `sys.path` liegen.
- `MQTTHelper` braucht zwei weitere Module: `umqttsimple.py` (im selben Verzeichnis) und für das Beispiel `wlan_helper.py` aus `wlan_helper/`. `mqtt_helper.py` selbst baut keine WLAN-Verbindung auf, sie muss vor `mqtt_connect()` stehen.

## Ausführen und Testen

Es gibt keinen Build, keinen Linter und kein Test-Framework. Die `_test.py`-Dateien sind Skripte, die auf einem angeschlossenen ESP32 laufen und deren Ausgabe man in der Konsole prüft. `pytest` funktioniert dafür nicht.

Das Repository legt kein Werkzeug zum Übertragen fest. Mit `mpremote` geht es zum Beispiel so, ohne Dateien auf das Board zu kopieren:

```
cd wlan_helper
mpremote mount . run wlan_helper_test.py
```

In `wlan_helper_test.py` müssen vorher SSID, Passwort und Hostname eingetragen werden. Echte Zugangsdaten nicht committen.

Für `mqtt_helper_test.py` reicht `mount` im Unterverzeichnis nicht, weil `wlan_helper.py` in einem anderen Verzeichnis liegt. Vom Projektverzeichnis aus (noch nicht auf einem Board ausprobiert):

```
mpremote mount . exec "import sys; sys.path.extend(['/remote/mqtt_helper', '/remote/wlan_helper'])" run mqtt_helper/mqtt_helper_test.py
```

Dort müssen zusätzlich Adresse, Port, Benutzer und Passwort des MQTT-Brokers eingetragen werden.

## WLANHelper

- `wlan_connect()` scannt, wählt unter den Access Points mit exakt passender SSID den mit dem höchsten RSSI und verbindet gezielt mit dessen BSSID. Scan, SSID-Filter und Auswahl stecken in `wlan_strongest_ap()`, das `available_networks` und `access_point` setzt und die BSSID als `bytes` zurückgibt. Das Interface muss dafür aktiv sein. Diese Auswahl ist der Zweck der Klasse (Router plus Repeater mit gleicher SSID) und muss bei Änderungen erhalten bleiben.
- Ergebnisse stehen danach in Attributen (`mac_address`, `network_config`, `rssi`, `access_point`, `available_networks`), `wlan_connect()` gibt nichts zurück.
- Wird die SSID nicht gefunden oder kommt innerhalb von `timeout` Sekunden (Standard 30) keine Verbindung zustande, wirft sie `OSError`. Nach einem Timeout ist das WLAN-Interface deaktiviert.
- Der Ländercode ist fest auf `DE` gesetzt.

## MQTTHelper

- Ablauf: Objekt anlegen, `mqtt_connect()`, dann `mqtt_publish()` bzw. `mqtt_set_callback()` und `mqtt_subscribe()`, eingehende Nachrichten mit `mqtt_check_msg()` abholen, am Ende `mqtt_disconnect()`. Der Callback muss vor `mqtt_subscribe()` gesetzt sein.
- Bei `OSError` in `mqtt_connect()`, `mqtt_publish()` und `mqtt_check_msg()` wartet die Klasse 5 Sekunden und startet das Board neu (`machine.reset()`). Anders als `WLANHelper` gibt sie den Fehler nicht an den Aufrufer weiter.
- Lehnt der Broker die Anmeldung ab (`MQTTException`, z.B. falsches Passwort), wirft `mqtt_connect()` `OSError` und startet nicht neu.
- `topic_pub` wird nur gespeichert. `mqtt_publish()` erwartet das vollständige Topic.
- `umqttsimple.py` stammt von Random Nerd Tutorials (Rui Santos) und ist angepasst: `publish()` wandelt `float` in Text mit zwei Nachkommastellen um, und Texte werden vor der Längenberechnung als UTF-8 kodiert (Umlaute). QoS 2 wird nicht unterstützt.

## RTCStore

- `store(temperature, humidity)` packt beide Werte mit `struct.pack('ff', ...)` (8 Byte) in den RTC-Speicher, `load()` gibt sie als Tupel zurück. Ist der Speicher leer, kommt `(None, None)`.
- `store()` überschreibt den gesamten Inhalt von `RTC().memory()`. `load()` erwartet dort genau diese 8 Byte, bei Daten anderer Länge wirft `struct.unpack` einen Fehler.
- `rtc_store_struct_test.py` braucht keine Einträge und überschreibt den RTC-Speicher mit Testwerten.

## MorseCodeGenerator

- `blink_morse(text)` ruft `text_to_morse()` und danach `morse_to_blink()` auf und blockiert mit `sleep_ms`, bis alles ausgegeben ist.
- Der Konstruktor nimmt `led_pin` (Standard 22, interne LED beim Lolin32 Lite) und `led_negativ` (Standard `False`). Für die interne LED des Lolin32 Lite muss `led_negativ=True` sein.
- `MORSE_CODE` enthält nur die Buchstaben A bis Z. Ziffern, Umlaute und Satzzeichen werden ohne Meldung übersprungen.
- `text_to_morse()` trennt Buchstaben durch ein Leerzeichen und Wörter durch drei. `morse_to_blink()` verlässt sich darauf. Die Zeiten stehen in `MorseCodeGenerator/README.md`, nach der letzten Ausgabe folgen noch 300 ms Pause.
- `morsecode_generator_led_test.py` braucht keine Einträge und blinkt `SOS` auf Pin 22.

## MAX17048

- Klasse `max1704x` für den LiPo-Fuel-Gauge MAX17048 (I2C-Adresse `0x36`). Datenblatt und Board-Bilder liegen in `MAX17048/doc_max17048/`.
- Der Konstruktor nimmt `_id`, `sda_pin` (Standard 12), `scl_pin` (Standard 13) und `freq`. Er verwendet `SoftI2C`, `_id` wird nur gespeichert. Antwortet der Sensor nicht, wirft er `ValueError`.
- `reset()` ist ein Power-On-Reset (`0x5400` an Register `0xFE`): Er setzt alle Register auf die Standardwerte und schätzt den Ladezustand neu, was nur bei ruhendem Akku sinnvoll ist. Der Konstruktor ruft ihn deshalb bewusst nicht auf. Der Chip bestätigt den Befehl nicht, der `OSError` wird abgefangen.
- `setAlertThreshold()` begrenzt auf 1 bis 32 Prozent.
- `getVCell()` liefert Volt, `getSoc()` Prozent (auf 100 begrenzt). `getCRate()` liefert die Änderung des Ladezustands in Prozent pro Stunde, `getChargeState()` macht daraus ab ±0,5 `charging`, `discharging` oder `idle`.
- `getVCell()` rechnet mit den oberen 12 Bit zu je 1,25 mV. Das ist die Anpassung an den MAX17048.
- Die Register-Konstanten sind mit `const()` in der Klasse definiert und werden in den Methoden ohne `self.` benutzt. Das setzt die Konstanten-Ersetzung von MicroPython voraus.
- `max1704x_test.py` ist auf den Lolin32 Lite eingestellt (SDA 19, SCL 23, Variable `SCK`). Für andere Boards die Pins umstellen.

## GY21_SHT21

- Klasse `SHT21` für den Temperatur- und Feuchtesensor SHT21/HTU21 auf dem GY-21-Modul (I2C-Adresse `0x40`). Datenblätter und Anschlusspläne liegen in `GY21_SHT21/doc_GY-21_HTU21_SHT21/`.
- Der Konstruktor nimmt `scl_pin` (Standard 23) und `sda_pin` (Standard 19), das sind die Pins beim Lolin32 Lite. Beim üblichen ESP32 (SCL 22, SDA 21) müssen sie angegeben werden. SCL steht vor SDA, anders als bei `max1704x`. Er verwendet `I2C(0)` und prüft nicht, ob der Sensor antwortet.
- Ist der Sensor nicht angeschlossen, wirft erst das Lesen `OSError` (`[Errno 19] ENODEV`). `gy21_sht21_temp_rh_test.py` gibt die Meldung aus und bricht mit dem Fehler ab (`raise`).
- `read_temperature()` und `read_humidity()` liefern bereits °C bzw. Prozent, nicht die Rohwerte. Die Rohwerte kommen aus `read_sensor(CMD_TEMP)` bzw. `read_sensor(CMD_HUM)`, umgerechnet wird mit `calc_temperature()` und `calc_humidity()`.
- Gemessen wird ohne Clock Stretching (`0xF3`, `0xF5`): Die Klasse wartet fest 86 ms (Temperatur) bzw. 30 ms (Feuchte) und liest dann.
- Das dritte Byte (CRC) wird gelesen, aber nicht geprüft. Die Feuchte wird nicht auf 0 bis 100 begrenzt.

## Konventionen

- Kommentare und README auf Deutsch, Konsolenausgaben und Fehlermeldungen der Klassen sowie Commit-Nachrichten auf Englisch.
- Die `.gitignore` ist die allgemeine Python-Vorlage und ignoriert `lib/`. Ein Verzeichnis dieses Namens, wie es auf MicroPython-Boards üblich ist, würde nicht eingecheckt.
