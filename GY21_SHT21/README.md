# GY-21 Modul
HTU21 / SHT21 Feuchtigkeit und Temperatur Sensor

Klasse die Feuchtigkeit und Temperatur auslesen kann über I2C.
Initialisiert mit den PINs für SDA und SCL. Beispiele:
| Board | SDA PIN | SCL PIN |
| --- | --- | --- |
| ESP32 (default)| 21 | 22 |
| ESP32 Lolin32 Lite | 19 | 23 |

# Methoden
Siehe dazu auch Beispieldatei `gy21_sht21_temp_rh_test.py`.

## read_temperature()
Liest die Temperatur aus und gibt diese in °C aus.

## read_humidity()
Liest die Feuchtigkeit aus und gibt diese in % aus

## calc_temperature()
Berechnet aus den Rohdaten die Temperatur, wird von `read_temperature()` intern bereits aufgerufen.

## calc_humidity()
Berechnet aus den Rohdaten die Feuchtigkeit, wird von `read_humidity()` intern bereits aufgerufen.

## read_sensor()
Die Rohwerte auslesen, `read_sensor(CMD_TEMP)` bzw. `read_sensor(CMD_HUM)`.
Wird von `read_temperature()` bzw. `read_humidity()` intern bereits aufgerufen.
