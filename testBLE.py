import asyncio
from bleak import BleakScanner

async def scan_ble():
    devices = await BleakScanner.discover(timeout=5.0)
    if not devices:
        print("Aucun périphérique BLE détecté")
    else:
        for d in devices:
            print(f"{d.name} - {d.address}")

asyncio.run(scan_ble())
