import machine
from time import sleep_ms

class MorseCodeGenerator:
    MORSE_CODE = {
    "A": ".-",    "B": "-...",  "C": "-.-.",  "D": "-..",
    "E": ".",     "F": "..-.",  "G": "--.",   "H": "....",
    "I": "..",    "J": ".---",  "K": "-.-",   "L": ".-..",
    "M": "--",    "N": "-.",    "O": "---",   "P": ".--.",
    "Q": "--.-",  "R": ".-.",   "S": "...",   "T": "-",
    "U": "..-",   "V": "...-",  "W": ".--",   "X": "-..-",
    "Y": "-.--",  "Z": "--.."
    }

    # Led-Pin und negative Logik der internen LED bei negative=True
    # 22 ist die interne LED bei Lolin32 Lite
    def __init__(self, led_pin = 22, led_negativ=False):
        self.led_pin = led_pin
        self.led_negativ = led_negativ
        self.led = machine.Pin(led_pin, machine.Pin.OUT)
        self.led_off()  # LED initial ausschalten

    # negative Logik der internen LED bei negative=True
    def led_on(self):
        self.led.value(0 if self.led_negativ else 1)
    def led_off(self):
        self.led.value(1 if self.led_negativ else 0)

    # Konvertiert Text in Morse Code
    def text_to_morse(self, text):
        morse_text = []
        for char in text.upper():
            if char == " ":
                morse_text.append(" ")
                continue
            code = self.MORSE_CODE.get(char)
            if code:
                morse_text.append(code)
        return " ".join(morse_text)

    # Konvertiert Morse Code zu blinkenden LED-Signalen
    def morse_to_blink(self, morse_code):
        for char in morse_code:
            if char == " ":
                # Wortabstand
                sleep_ms(7 * 100)
                continue

            for i, symbol in enumerate(char):
                # Punkt = 1 Einheit, Strich = 3 Einheiten
                duration = 100 if symbol == "." else 300

                self.led_on()
                sleep_ms(duration)
                self.led_off()

                # Abstand zwischen Morsezeichen
                if i < len(char) - 1:
                    sleep_ms(100)

            # Abstand zwischen Buchstaben
            sleep_ms(300)

    # Blinkt den Morse Code für den gegebenen Text
    def blink_morse(self, text):
        morse_code = self.text_to_morse(text)
        self.morse_to_blink(morse_code)
