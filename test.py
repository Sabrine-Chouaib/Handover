from bleak import BleakScanner
import asyncio

async def test():
    print("Scan BLE…")
    devices = await BleakScanner.discover(timeout=5.0)
    for d in devices:
        print(d.address, d.name)

asyncio.run(test())
