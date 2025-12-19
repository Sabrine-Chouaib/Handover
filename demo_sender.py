# demo_sender_handover.py
import asyncio
from middleware import Middleware
from transports.lora_sim import LoRaSimTransport
from transports.mqtt_transport import MQTTTransport
from transports.ble_transport import BLETransport

# Couleurs console
class bcolors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RED = '\033[91m'
    RESET = '\033[0m'

async def run_demo():
    lora = LoRaSimTransport(latency=1.0, loss_rate=0.1)
    mqtt = MQTTTransport(broker="localhost", port=1883, topic="test/middleware")
    ble = BLETransport()

    mw = Middleware(transports={"mqtt": mqtt, "ble": ble, "lora": lora})

    current_transport_name = None

    print("=== Démarrage demo handover ===\n")
    while True:
        transport = await mw.pick_transport()
        if not transport:
            print(f"{bcolors.RED}Aucun transport disponible ! Attente 2s...{bcolors.RESET}")
            await asyncio.sleep(2)
            continue

        # Affichage du changement de transport
        if transport.name != current_transport_name:
            color = bcolors.GREEN if transport.name == "mqtt" else \
                    bcolors.YELLOW if transport.name == "lora" else bcolors.BLUE
            print(f"{color}Handover → Transport choisi : {transport.name}{bcolors.RESET}")
            current_transport_name = transport.name

        try:
            result = await transport.send(b"Hello Middleware!")
            print(f"{color}Message envoyé : {result}{bcolors.RESET}")
        except Exception as e:
            print(f"{bcolors.RED}Erreur pendant l'envoi : {e}{bcolors.RESET}")
            # Force changement de transport à la prochaine boucle
            current_transport_name = None

        await asyncio.sleep(3)  # pause entre les envois

if __name__ == "__main__":
    asyncio.run(run_demo())
