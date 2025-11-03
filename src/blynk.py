"""Blynk MQTT client"""

from typing import Callable, Dict
from umqtt.simple import MQTTClient # type:ignore pylint: disable=no-name-in-module

Handler = Callable[[bytes], None]

class BlynkMqtt:
    """Blynk MQTT client"""
    _client: MQTTClient
    _handlers: Dict[bytes, Handler] = {}

    def __init__(self, broker: str, port: int, client: str, token: str):
        self._client = MQTTClient(
            server=broker,
            port=port,
            client_id=client,
            user="device",
            password=token,
            ssl=False,
        )

    def connect(self) -> None:
        """Connect to MQTT broker"""
        self._client.connect(clean_session=True)

    def bind(self, handlers: Dict[bytes, Handler]) -> None:
        """Subscribe to MQTT topics"""
        self._handlers = handlers
        def callback(topic: bytes, msg: bytes) -> None:
            if handle := handlers.get(topic, None):
                handle(msg)
        self._client.set_callback(callback)
        for topic in handlers.keys():
            self._client.subscribe(topic)

    def loop(self) -> None:
        """Loop the MQTT client"""
        try:
            self._client.wait_msg()
        except OSError as error:
            print(f"Connection error: {error}")
            self._client.disconnect()
            self.connect()
            self.bind(self._handlers)
