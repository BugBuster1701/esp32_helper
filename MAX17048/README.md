# max1704x
Klasse, angepasst für **MAX17048**, zur Abfrage der Akku Werte über I2C.

Initialisiert mit den PINs für SDA und SCL. Beispiele:
| Board | SDA PIN | SCL PIN |
| --- | --- | --- |
| ESP32 | 21 | 22 |
| ESP32 Lolin32 Lite | 19 | 23 |
| RP2040 (default) | 12 | 13|

# Methoden
Die wichtigsten Methoden, mehr siehe in der Beispieldatei `max1704x_test.py`.

## getVCell()
Verbleibende Zellspannung in Volt.

## getSoc()
Ladezustand in Prozent.

## getChargeState()
Ladezustand als: charging|discharging|idle
