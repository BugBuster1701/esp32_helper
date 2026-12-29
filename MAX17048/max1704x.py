"""
{Andre Peeters 2017/10/31}<https://github.com/andrethemac/max17043.py/tree/master>

https://github.com/UNIT-Electronics/MAX1704X_lib/blob/main/Software/MicroPython/example/max1704x.py

Description: This is a Micropython library for the MAX17043/17044 LiPo fuel gauge.  
Creation date: 2017/10/31
Modification date:
Version: 1.0
Dependencies: binascii, machine
modified by: @Cesar

Angepasst für 17048, vcell Berechnung
Der MAX17048 verwendet beim VCELL-Register eine Auflösung von 1,25 mV pro LSB.
modified by: @BugBuster1701
"""
from machine import Pin, SoftI2C
import binascii
import time
from micropython import const

class max1704x:
    REGISTER_VCELL = const(0X02)
    REGISTER_SOC = const(0X04)
    REGISTER_MODE = const(0X06)
    REGISTER_VERSION = const(0X08)
    REGISTER_CONFIG = const(0X0C)
    REGISTER_COMMAND = const(0XFE)
    REGISTER_CRATE = const(0X16)
    _MAX1704X_RESET_SOC_READY = 0.192


    def __init__(self, _id=0, sda_pin=12, scl_pin=13, freq=400000):
        """
        Initializes the I2C connection and checks for sensor presence.
        """
        self._id = _id
        self.freq = freq
        self.sda_pin = sda_pin
        self.scl_pin = scl_pin
        self.i2c = SoftI2C(sda=Pin(self.sda_pin), scl=Pin(self.scl_pin), freq=self.freq)
        self.max1704xAddress = 0x36  # Expected address for MAX1704X

        if not self.sensor_exists():
            raise ValueError("MAX1704X sensor not found on I2C bus.")



    def __str__(self):
        """
        String representation of the values.
        """
        rs  = "The I2C address is {}\n".format(self.max1704xAddress)
        rs += "The I2C pins are SDA: {} and SCL: {}\n".format(self.sda_pin, self.scl_pin)
        rs += "The version is {}\n".format(self.getVersion())
        rs += "VCell is {} V\n".format(self.getVCell())
        rs += "Compensate value is {}\n".format(self.getCompensateValue())
        rs += "The alert threshold is {} %\n".format(self.getAlertThreshold())
        rs += "Is it in alert? {}\n".format(self.inAlert())
        return rs
    
    def sensor_exists(self):
        """
        Quickly checks if the sensor responds at the expected I2C address.
        Returns True if found, False otherwise.
        """
        try:
            # Attempt to read a known register to confirm the sensor is connected
            self.i2c.readfrom_mem(self.max1704xAddress, self.REGISTER_VERSION, 1)
            return True
        except OSError:
            # If there's an I2C error, assume the device is not connected
            return False

    def address(self):
        """
        Returns the I2C address.
        """
        return self.max1704xAddress

    def reset(self):
        """
        Resets the sensor (power-on reset, includes a quick start).
        Restores all registers to their default values.
        """
        try:
            self.__writeRegister(REGISTER_COMMAND, binascii.unhexlify('5400'))
        except OSError:
            # The IC does not acknowledge the reset command
            pass
        time.sleep(self._MAX1704X_RESET_SOC_READY)

    def getVCell(self):
        """
        Gets the remaining volts in the cell.
        """
        buf = self.__readRegister(REGISTER_VCELL)
        # return (buf[0] << 4 | buf[1] >> 4) / 1000.0
        return ((buf[0] << 4) | (buf[1] >> 4)) * 0.00125

    def getSoc(self):
        """
        Gets the state of charge.
        """
        buf = self.__readRegister(REGISTER_SOC)
        soc = (buf[0] + (buf[1] / 256.0))
        return min(soc, 100.0)

    def getVersion(self):
        """
        Gets the version of the max1704x module.
        """
        buf = self.__readRegister(REGISTER_VERSION)
        return (buf[0] << 8) | (buf[1])

    def getCompensateValue(self):
        """
        Gets the compensation value.
        """
        return self.__readConfigRegister()[0]

    def getAlertThreshold(self):
        """
        Gets the alert level.
        """
        return (32 - (self.__readConfigRegister()[1] & 0x1f))

    def setAlertThreshold(self, threshold):
        """
        Sets the alert level in percent (1 to 32).
        """
        threshold = max(1, min(threshold, 32))
        buf = bytearray(self.__readConfigRegister())
        buf[1] = (buf[1] & 0xE0) | (32 - threshold)
        self.__writeConfigRegister(buf)

    def inAlert(self):
        """
        Checks if the max1704x module is in alert.
        """
        return (self.__readConfigRegister())[1] & 0x20

    def clearAlert(self):
        """
        Clears the alert.
        """
        buf = bytearray(self.__readConfigRegister())
        buf[1] &= 0xDF  # ALRT bit
        self.__writeConfigRegister(buf)

    def quickStart(self):
        """
        Performs a quick reset.
        """
        self.__writeRegister(REGISTER_MODE, binascii.unhexlify('4000'))

    def read_register(self, address):
        buf = self.__readRegister(address)
        return (buf[0] << 8) | buf[1]

    def print_registers(self):
        registers = {
            "VCELL":   0x02,
            "SOC":     0x04,
            "MODE":    0x06,
            "VERSION": 0x08,
            "HIBRT":   0x0A,
            "CONFIG":  0x0C,
            "CRATE":   0x16,
            "STATUS":  0x1A,
        }

        for name, address in registers.items():
            value = self.read_register(address)
            print("{:<8} 0x{:04X}".format(name, value))
    
    def print_table(self):
        for address in range(0x40, 0x80, 2):
            buf = self.__readRegister(address)
            value = (buf[0] << 8) | buf[1]

            print("0x{:02X}: 0x{:04X}".format(address, value))

    def getCRate(self):
        """
        Gets the C-rate.
        """
        buf = self.__readRegister(REGISTER_CRATE)
        value = (buf[0] << 8) | buf[1]

        # 16-bit signed
        if value & 0x8000:
            value -= 0x10000

        return value * 0.208

    def getChargeState(self):
        crate = self.getCRate()

        if crate > 0.5:
            return "charging"
        elif crate < -0.5:
            return "discharging"
        else:
            return "idle"

    def __readRegister(self, address):
        """
        Reads the register at the specified address, always returns 2 bytes.
        """
        return self.i2c.readfrom_mem(self.max1704xAddress, address, 2)

    def __readConfigRegister(self):
        """
        Reads the configuration register, always returns 2 bytes.
        """
        return self.__readRegister(REGISTER_CONFIG)

    def __writeRegister(self, address, buf):
        """
        Writes the buf to the register address.
        """
        self.i2c.writeto_mem(self.max1704xAddress, address, buf)

    def __writeConfigRegister(self, buf):
        """
        Writes the buf to the configuration register.
        """
        self.__writeRegister(REGISTER_CONFIG, buf)

    def deinit(self):
        """
        Turns off the peripheral.
        """
        self.i2c.deinit()


