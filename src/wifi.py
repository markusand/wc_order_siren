"""WiFi class"""

from time import sleep
from network import WLAN, STA_IF


class WiFi:
    """WiFi class"""
    _wlan: WLAN

    def __init__(self, ssid: str, password: str, attempts: int = 10):
        self._wlan = WLAN(STA_IF)
        self._wlan.active(True)
        self._wlan.connect(ssid, password)

        while not self._wlan.isconnected():
            sleep(1)
            attempts -= 1
            print(".", end="")
            if attempts == 0:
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
