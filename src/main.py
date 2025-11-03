"""WiFi-connected LED controller using Blynk MQTT for remote control."""

# pylint: disable=broad-except

from time import sleep
from utoml import load as load_config
from wifi import WiFi
from blynk import BlynkMqtt
from relay import Relay
from led import Led

CONNECTION_ATTEMPTS = const(10)

def main():
    """Main function"""
    config = load_config("config.toml")
    alarm_seconds = config.get("ALARM_SECONDS", 2)

    led = Led(2)
    relay = Relay(5)

    print("Booting...")
    led.on()
    sleep(5)
    led.off()

    print("Connecting to WiFi...", end="")
    led.blink(period=2000)
    wifi = WiFi(**config.get("wifi", {}), attempts=CONNECTION_ATTEMPTS)
    led.halt()
    print(f"Done! IP: {wifi.ip}")

    print("Connecting to Blynk...", end="")
    led.blink(period=1000)
    blynk = BlynkMqtt(**config.get("mqtt", {}))
    blynk.connect()
    blynk.bind({
        b"downlink/ds/Switch Control": lambda _: relay.on(alarm_seconds),
    })
    led.halt()
    print("Done!")

    try:
        led.off()
        while True:
            blynk.loop()

    except Exception as error:
        print(f"Error: {error}")
        wifi.disconnect()
        led.on()

main()
