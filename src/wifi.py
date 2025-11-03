"""WiFi class"""

from machine import Pin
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

        led = Pin(2, Pin.OUT)
        led.value(1) # Led off (inverted logic)

        attempts = 0
        while not self._wlan.isconnected():
            led.value(not led.value())
            sleep(1)
            attempts += 1
            if attempts >= CONNECTION_ATTEMPTS:
                led.value(0)
                raise OSError("WiFi connection failed")

        led.value(1)

    @property
    def ip(self):
        """Return IP address"""
        ip, *_ = self._wlan.ifconfig()
        return ip

    def disconnect(self):
        """Disconnect from WiFi"""
        self._wlan.disconnect()
        self._wlan.active(False)
