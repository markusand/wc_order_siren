"""WiFi class"""

from time import sleep
from network import WLAN, STA_IF

CONNECTION_ATTEMPTS = const(5)

class WiFi:
    """WiFi class"""
    _wlan: WLAN

    def __init__(self, ssid: str, password: str):
        self._wlan = WLAN(STA_IF)
        self._wlan.active(True)
        self._wlan.connect(ssid, password)

        attempts = 0
        while not self._wlan.isconnected():
            sleep(1)
            attempts += 1
            if attempts >= CONNECTION_ATTEMPTS:
                raise OSError("WiFi connection failed")

    @property
    def ip(self):
        """Return IP address"""
        ip, *_ = self._wlan.ifconfig()
        return ip

    def disconnect(self):
        """Disconnect from WiFi"""
        self._wlan.disconnect()
        self._wlan.active(False)
