# mqtt_receive.py
import paho.mqtt.client as mqtt

BROKER = "localhost"  # ou "test.mosquitto.org"
TOPIC = "test/middleware"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connecté au broker ✅")
        client.subscribe(TOPIC)
        print(f"Abonné au topic : {TOPIC}")
    else:
        print(f"Erreur de connexion rc={rc}")

def on_message(client, userdata, msg):
    print(f"Message reçu sur {msg.topic} : {msg.payload.decode()}")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, 1883, 60)

# Lance la boucle pour recevoir les messages
client.loop_forever()
