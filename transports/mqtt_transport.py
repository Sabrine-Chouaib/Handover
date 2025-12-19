# transports/mqtt_transport.py
import asyncio
import paho.mqtt.client as mqtt

class MQTTTransport:
    def __init__(self, broker="localhost", port=1883, topic="test/middleware"):
        self.name = "mqtt"
        self.broker = broker
        self.port = port
        self.topic = topic
        self.client = mqtt.Client()
        self._connected = False

    async def is_available(self):
        """Connexion rapide pour vérifier MQTT"""
        try:
            self.client.loop_stop()  # stoppe toute boucle précédente
            self.client.connect(self.broker, self.port, 2)  # timeout 2s
            self.client.loop_start()
            self._connected = True
            return True
        except Exception as e:
            print("Erreur MQTT:", e)
            self._connected = False
            return False


    async def send(self, payload: bytes):
        if not self._connected:
            raise RuntimeError("MQTT non connecté")
        self.client.publish(self.topic, payload)
        return "ok_mqtt"
