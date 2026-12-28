"""
Diese Micropython Klasse speichert zwei float Werte, Temperatur und Luftfeuchtigkeit, in dem RTC Speicher eines ESP32.
Die Werte können mit der Funktion store() gespeichert und mit der Funktion load() wieder geladen werden.
"""
from machine import RTC
import struct

class RTCStore:
    def __init__(self):
        self.rtc = RTC()

    def store(self, temperature, humidity):
        """
        Speichert die Temperatur und Luftfeuchtigkeit im RTC Speicher.
        :param temperature: float Wert der Temperatur
        :param humidity: float Wert der Luftfeuchtigkeit
        """
        data = struct.pack('ff', temperature, humidity)
        self.rtc.memory(bytearray(data))

    def load(self):
        """
        Lädt die Temperatur und Luftfeuchtigkeit aus dem RTC Speicher.
        :return: tuple (temperature, humidity)
        """
        data = self.rtc.memory()
        if data:
            temperature, humidity = struct.unpack('ff', data)
            return (temperature, humidity)
        else:
            return None, None
