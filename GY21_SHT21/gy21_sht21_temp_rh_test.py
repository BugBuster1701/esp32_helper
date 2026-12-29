from machine import I2C
from time import sleep

from gy21_sht21_temp_rh import SHT21

sensor = SHT21(23,19)
while True:
    raw_temp = sensor.read_temperature()
    temperature = sensor.calc_temperature(raw_temp)

    raw_hum = sensor.read_humidity()
    humidity = sensor.calc_humidity(raw_hum)

    print("Temperature: {:.2f} °C".format(temperature))
    print("Humidity: {:.2f} %".format(humidity))
    sleep(2)
