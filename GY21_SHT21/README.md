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
Liest die Temperatur Rohdaten aus. Für den Wert in °C muss `calc_temperature()` anschließend genutzt werden.

## read_humidity()
Liest die Feuchtigkeit Rohdaten aus. Für den Wert in °C muss `calc_humidity()` anschließend genutzt werden.

## calc_temperature()
Berechnet aus den Rohdaten der Temperatur den Wert in °C um.

## calc_humidity()
Berechnet aus den Rohdaten der Feuchtigkeit den Wert in % um.

