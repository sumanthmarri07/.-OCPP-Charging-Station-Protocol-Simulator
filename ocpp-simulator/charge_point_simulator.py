import asyncio
import websockets
import json
import sys
from datetime import datetime

async def simulate(cp_id):
    async with websockets.connect("ws://localhost:9000") as ws:
        await ws.send(json.dumps([2, "1", "BootNotification", {
            "chargePointVendor": "EV Manufacturer",
            "chargePointModel": "EV-Charger-01",
            "chargePointSerialNumber": cp_id
        }]))
        print("BootNotification sent")
        await asyncio.sleep(2)
        
        await ws.send(json.dumps([2, "2", "StartTransaction", {
            "connectorId": 1, 
            "idTag": "user01", 
            "timestamp": datetime.now().isoformat(), 
            "meterStart": 0
        }]))
        print("StartTransaction sent")
        
        for i in range(5):
            await ws.send(json.dumps([2, str(100+i), "MeterValues", {
                "connectorId":1,
                "transactionId":1,
                "meterValue":[{
                    "sampledValue":[{
                        "value": str(15 + i*5)
                    }]
                }]
            }]))
            print(f"MeterValues sent - {15 + i*5} kWh")
            await asyncio.sleep(2)
        
        await ws.send(json.dumps([2, "3", "StopTransaction", {
            "transactionId":1, 
            "timestamp": datetime.now().isoformat(), 
            "meterStop": 850
        }]))
        print("StopTransaction sent")

if __name__ == "__main__":
    cp_id = sys.argv[1] if len(sys.argv)>1 else "CP_001"
    asyncio.run(simulate(cp_id))
