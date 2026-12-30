from machine import I2C
from time import sleep

from gy21_sht21_temp_rh import SHT21

sensor = SHT21(23,19)
while True:
    try:
        sleep(0.1) # Warten, bis der Sensor bereit ist
        temperature = sensor.read_temperature()
        sleep(0.1) # Warten, bis der Sensor bereit ist
        humidity = sensor.read_humidity()
    except Exception as e:
        print(f"Fehler beim Lesen des Sensors: {e}")
        # [Errno 19] ENODEV. wenn Sensor nicht angeschlossen ist.
        raise

    print("Temperature: {:.2f} °C".format(temperature))
    print("Humidity: {:.2f} %".format(humidity))
    sleep(2)
