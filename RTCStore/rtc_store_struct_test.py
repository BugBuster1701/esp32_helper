
from rtc_store_struct import RTCStore

def test_rtc_store():
    rtc_store = RTCStore()

    # Testwerte
    test_temperature = 23.5
    test_humidity = 45.2

    # Speichern der Testwerte
    rtc_store.store(test_temperature, test_humidity)

    # Laden der Werte aus dem RTC Speicher
    loaded_temperature, loaded_humidity = rtc_store.load()

    # Überprüfen, ob die geladenen Werte den gespeicherten Werten entsprechen
    assert loaded_temperature == test_temperature, f"Erwartet: {test_temperature}, aber erhalten: {loaded_temperature}"
    assert loaded_humidity == test_humidity, f"Erwartet: {test_humidity}, aber erhalten: {loaded_humidity}"

    print("RTCStore Test erfolgreich bestanden.")

if __name__ == "__main__":
    test_rtc_store()
