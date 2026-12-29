
from machine import Pin, I2C
from time import sleep

class SHT21:
    SENSOR_ADDR = 0x40
    CMD_TEMP = 0xF3
    CMD_HUM = 0xF5
    TEMPERATURE_WAIT_TIME = 0.086  # (datasheet: typ=66, max=85)
    HUMIDITY_WAIT_TIME = 0.030     # (datasheet: typ=22, max=29)
    SCL_PIN = 23 # Konstante SCL bei Lolin32 Lite, Standard 22
    SDA_PIN = 19 # Konstante SDA bei Lolin32 Lite, Standard 21

    def __init__(self, scl_pin=SCL_PIN, sda_pin=SDA_PIN):
        self.i2c = I2C(0, scl=Pin(scl_pin), sda=Pin(sda_pin)) # , freq=400000

    def read_sensor(self, cmd):
        self.i2c.writeto(self.SENSOR_ADDR, bytearray([cmd]))
        sleep(self.TEMPERATURE_WAIT_TIME if cmd == self.CMD_TEMP else self.HUMIDITY_WAIT_TIME)
        data = self.i2c.readfrom(self.SENSOR_ADDR, 3)
        return (data[0] << 8 | data[1]) & 0xFFFC

    def calc_temperature(self, raw_temp):
        return -46.85 + 175.72 * (raw_temp / 65536.0)

    def calc_humidity(self, raw_hum):
        return -6.0 + 125.0 * (raw_hum / 65536.0)

    def read_temperature(self):
        raw_temp = self.read_sensor(self.CMD_TEMP)
        return self.calc_temperature(raw_temp)

    def read_humidity(self):
        raw_hum = self.read_sensor(self.CMD_HUM)
        return self.calc_humidity(raw_hum)
