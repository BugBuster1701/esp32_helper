# RTSStore
Diese Micropython Klasse speichert zwei float Werte, Temperatur und Luftfeuchtigkeit, in dem RTC Speicher eines ESP32.
Die Werte können mit der Funktion store() gespeichert und mit der Funktion load() wieder geladen werden.

# Methoden
## store()
Speichert die Temperatur und Luftfeuchtigkeit im RTC Speicher.
- param temperature: float Wert der Temperatur
- param humidity: float Wert der Luftfeuchtigkeit

## load()
Lädt die Temperatur und Luftfeuchtigkeit aus dem RTC Speicher.
- return: tuple (temperature, humidity)
