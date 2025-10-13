"""WiFi-connected LED controller using Blynk MQTT for remote control."""

from utoml import load as load_config
from wifi import WiFi
from blynk import BlynkMqtt
from relay import Relay

def main():
    """Main function"""
    config = load_config("config.toml")
    alarm_seconds = config.get("ALARM_SECONDS", 2)

    relay = Relay(5)

    print("Connecting to WiFi...", end="")
    wifi = WiFi(**config.get("wifi", {}))
    print(f"Done! IP: {wifi.ip}")

    print("Connecting to Blynk...", end="")
    blynk = BlynkMqtt(**config.get("mqtt", {}))
    blynk.connect()
    blynk.bind({
        b"downlink/ds/Switch Control": lambda _: relay.on(alarm_seconds),
    })
    print("Done!")

    while True:
        blynk.loop()


if __name__ == "__main__":
    main()
