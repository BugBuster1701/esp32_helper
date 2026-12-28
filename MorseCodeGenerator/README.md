# MorseCodeGenerator
Klasse kann einen Text als Morsecode über ein GIO PIN ausgeben an der z.B. eine LED angeschlossen ist.
Dabei muss beim Initialisieren die LED PIN angegeben werden, optional kann eine negative Logik definiert werden, sinnvoll bei internen LEDs die bei LOW aktiv sind und bei HIGH inaktiv.

Zeitliche Abstände:
- zwischen Buchstaben: 300ms
- zwischen Wörtern: 700ms
- ein "Punkt": 100ms lang
- ein "Strich":300ms lang
- Einheitenabstand: 100ms
Punkt = 1 Einheit, Strich = 3 Einheiten

# Methoden
## blink_morse()
Text als Parameter wird aus Morsecode ausgebenen auf der PIN wie bei der Initialisierung definiert.

## weitere
Die Klasse selbst hat noch weitere Methoden die intern aufgerufen werden.


