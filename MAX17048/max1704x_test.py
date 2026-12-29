from max1704x import max1704x

# Initialize max17043/max17048 with the pins

# ESP32
# _id=-1
# SDA=21
# SCK=22

# ESP32 Lolin32 Lite
_id=-1
SDA = 19 # Konstante SDA bei Lolin32 Lite, Standard 21
SCK = 23 # Konstante SCL bei Lolin32 Lite, Standard 22

# RP2040
#_id=0
#SDA=12
#SCK=13
my_sensor = max1704x(_id, sda_pin=SDA, scl_pin=SCK)

# Reset
my_sensor.reset()

# Get the I2C address of the sensor
print("I2C-Adresse des Sensors:", hex(my_sensor.address()))

# Get the version of the max1704x module
print("MAX1704X Modul Version:", my_sensor.getVersion())

# Get the remaining voltage in the cell
print("Verbleibende Zellspannung (V):", my_sensor.getVCell())

# Get the state of charge
print("Ladezustand (%):", my_sensor.getSoc())

# Get the compensation value
print("Kompensationswert:", my_sensor.getCompensateValue())

# Set the alert threshold (in percentage)
my_sensor.setAlertThreshold(20)  # Set alert threshold to 20%

# Get the alert threshold
print("Alarmschwelle (%):", my_sensor.getAlertThreshold())

# Check if the sensor is in alert
print("Im Alarmzustand?:", "Ja" if my_sensor.inAlert() else "Nein")

print("C-Rate:", my_sensor.getCRate())
print("Ladezustand:", my_sensor.getChargeState()) # charging|discharging|idle

# Perform a quick start reset of the sensor
#my_sensor.quickStart()



my_sensor.print_registers()

#my_sensor.print_table()
