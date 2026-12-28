import machine
import network
import time
import ubinascii


class WLANHelper:
    def __init__(self, ssid, password, hostname):
        self.ssid = ssid
        self.password = password
        self.hostname = hostname
        self.mac_address = None
        self.network_config = None
        self.rssi = None
        self.access_point = None
        self.available_networks = []

    # timeout: maximale Wartezeit auf die Verbindung in Sekunden
    def wlan_connect(self, timeout=30):
        # Ländereinstellung
        network.country('DE')

        # Hostnamen setzen (max. 32 Zeichen)
        network.hostname(self.hostname)

        # WLAN aktivieren
        wlan = network.WLAN(network.STA_IF)
        wlan.active(False)
        wlan.active(True)

        # MAC-Adresse abrufen und formatieren
        mac = wlan.config('mac')
        self.mac_address = ubinascii.hexlify(mac, "-").decode("utf-8")

        # Vorhandene Verbindung trennen, damit die AP-Auswahl
        # anhand des aktuellen Scans erfolgt.
        if wlan.isconnected():
            wlan.disconnect()
            time.sleep_ms(200)

        bssid = self.wlan_strongest_ap()

        # Verbindung gezielt mit der BSSID des stärksten AP aufbauen.
        print("Connecting to WLAN...")

        try:
            wlan.connect(self.ssid, self.password, bssid=bssid)
        except OSError:
            # Fehler beim Verbindungsaufbau weitergeben.
            raise

        start = time.ticks_ms()

        while not wlan.isconnected():
            if time.ticks_diff(time.ticks_ms(), start) >= timeout * 1000:
                # Weitere Verbindungsversuche im Hintergrund beenden.
                wlan.disconnect()
                wlan.active(False)
                raise OSError("WLAN connection to '{}' timed out after {} s".format(self.ssid, timeout))

            time.sleep(1)
            machine.idle()

        self.network_config = wlan.ifconfig()
        self.rssi = wlan.status('rssi')

        print("Connected to WLAN.")
        print("Network config:", self.network_config)
        print("Connection RSSI: {} dBm".format(self.rssi))

    # WLAN-Netze scannen, stärksten Access Point mit passender SSID in
    # self.access_point ablegen und dessen BSSID (bytes) zurückgeben.
    # Das WLAN-Interface muss dafür bereits aktiv sein.
    def wlan_strongest_ap(self):
        wlan = network.WLAN(network.STA_IF)

        print("Scanning for WLAN networks...")

        # Verfügbare WLAN-Netze scannen
        self.available_networks = wlan.scan()

        # Nur Access Points mit exakt passender SSID berücksichtigen.
        matching_networks = [
            ap for ap in self.available_networks
            if ap[0].decode("utf-8") == self.ssid
        ]

        if not matching_networks:
            raise OSError("WLAN network '{}' not found".format(self.ssid))

        # Ein höherer (weniger negativer) RSSI-Wert ist besser.
        strongest_ap = max(matching_networks, key=lambda ap: ap[3])

        ssid, bssid, channel, rssi, authmode, hidden = strongest_ap

        self.access_point = {
            "ssid": ssid.decode("utf-8"),
            "bssid": ubinascii.hexlify(bssid, ":").decode("utf-8"),
            "channel": channel,
            "rssi": rssi,
            "authmode": authmode
        }

        print("Selected access point:")
        print("  SSID:   {}".format(self.access_point["ssid"]))
        print("  BSSID:  {}".format(self.access_point["bssid"]))
        print("  Channel: {}".format(self.access_point["channel"]))
        print("  RSSI:   {} dBm".format(self.access_point["rssi"]))

        return bssid

    # WLAN trennen und deaktivieren
    def wlan_disconnect(self):
        wlan = network.WLAN(network.STA_IF)

        if wlan.isconnected():
            wlan.disconnect()
            wlan.active(False)
            time.sleep_ms(100)
