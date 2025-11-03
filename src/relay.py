"""Relay class"""

from time import sleep
from machine import Pin

class Relay(Pin):
    """Relay class"""

    def __init__(self, pin: int):
        super().__init__(pin, Pin.OUT)
        self.off()

    def on(self, time: int | None = None) -> None:
        """Turn on the led"""
        super().on()
        if time is not None:
            sleep(time)
            self.off()

    def toggle(self) -> None:
        """Toggle the led"""
        self.value(not self.value())
