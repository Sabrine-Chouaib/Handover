# transports/lora_sim.py

import asyncio
import random
import time

class LoRaSimTransport:
    def __init__(self, latency=1.0, loss_rate=0.1):
        """
        latency : latence simulée (en secondes)
        loss_rate : probabilité de perte (entre 0 et 1)
        """
        self.name = "lora"
        self.latency = latency
        self.loss_rate = loss_rate
        self.temp_down_until = 0

    async def is_available(self):
        """Toujours disponible sauf panne simulée."""
        return time.time() >= self.temp_down_until

    async def mark_unavailable_temporarily(self, secs=5):
        """Simule une panne temporaire du réseau LoRa."""
        self.temp_down_until = time.time() + secs

    async def send(self, payload: bytes):
        """
        Envoi simulé :
        - latence élevée (LoRa = lent)
        - probabilité de perte de paquet
        """
        await asyncio.sleep(self.latency + random.uniform(0, 0.3))

        # perte simulée
        if random.random() < self.loss_rate:
            raise RuntimeError("LoRaSim: paquet perdu (simulé)")

        return "ok_simulated"
