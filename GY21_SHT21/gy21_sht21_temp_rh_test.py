from machine import I2C
from time import sleep

from gy21_sht21_temp_rh import SHT21

sensor = SHT21(23,19)
while True:
    temperature = sensor.read_temperature()

    humidity = sensor.read_humidity()

    print("Temperature: {:.2f} °C".format(temperature))
    print("Humidity: {:.2f} %".format(humidity))
    sleep(2)
