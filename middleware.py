# middleware.py
import asyncio

class Middleware:
    def __init__(self, transports: dict):
        """
        transports : dict { "mqtt": obj, "ble": obj, "lora": obj }
        Chaque transport doit avoir :
            - name (str)
            - is_available() -> bool ou awaitable
            - send(payload) -> awaitable
        """
        self.transports = transports
        self.priority = ["mqtt", "ble", "lora"]  # ordre de préférence
        self.current = None  # transport en cours d'utilisation

    async def check_availability(self):
        """
        Vérifie quels transports sont disponibles.
        Retourne : liste triée selon la priorité
        """
        available = []
        for name in self.priority:
            transport = self.transports.get(name)
            if transport:
                try:
                    ok = await transport.is_available()
                    if ok:
                        available.append(name)
                except:
                    pass
        return available

    async def pick_transport(self):
        """
        Choisit le meilleur transport disponible.
        Maintient le transport actuel si toujours OK.
        """
        available = await self.check_availability()

        if not available:
            return None

        # si celui utilisé est encore dispo → on le garde
        if self.current in available:
            return self.transports[self.current]

        # sinon on prend le plus prioritaire
        chosen = available[0]
        self.current = chosen
        return self.transports[chosen]
