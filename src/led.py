"""Led class with inverted logic"""

from time import sleep
from machine import Pin, Timer

class Led(Pin):
    """Led class with inverted logic"""
    _timer: Timer | None

    def __init__(self, pin: int):
        super().__init__(pin, Pin.OUT)
        self.off()

    def off(self) -> None:
        """Turn off the led"""
        self.value(1)

    def on(self, time: int | None = None) -> None:
        """Turn on the led"""
        self.value(0)
        if time is not None:
            sleep(time)
            self.off()

    def toggle(self) -> None:
        """Toggle the led"""
        self.value(not self.value())

    def blink(self, times: int | None = None, period: int = 1000) -> None:
        """Blink the led"""
        period = round(period / 2)

        def _toggle(_: Timer):
            nonlocal times
            self.toggle()
            times = times - 1 if times and self.value() else times
            if times == 0:
                self.halt()

        self._timer = Timer(-1)
        self._timer.init(period=period, mode=Timer.PERIODIC, callback=_toggle)

    def halt(self):
        """Halt the led blinking"""
        if self._timer is not None:
            self._timer.deinit()
            self.off()
