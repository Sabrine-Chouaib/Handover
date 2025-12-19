# transports/ble_transport.py

import asyncio
from bleak import BleakScanner

class BLETransport:
    def __init__(self, target_address="4C:24:5C:07:25:81"):  # JBL
        self.name = "ble"
        self.device = None
        self.target_address = target_address

    async def is_available(self):
        print("[BLE] Scan…")
        devices = await BleakScanner.discover(timeout=4.0)
        for d in devices:
            if d.address == self.target_address:
                self.device = d
                print("[BLE] JBL détecté !")
                return True
        print("[BLE] Non détecté.")
        return False

    async def send(self, payload: bytes):
        """Simule l'envoi BLE (car JBL ne permet pas l'envoi GATT)."""
        await asyncio.sleep(0.2)
        return f"ok_ble (JBL simulated)"
