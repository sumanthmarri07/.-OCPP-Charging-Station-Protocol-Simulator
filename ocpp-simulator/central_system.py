import asyncio
import websockets
import json
import sqlite3
from datetime import datetime

conn = sqlite3.connect('ocpp_log.db')
conn.execute('''CREATE TABLE IF NOT EXISTS transactions 
                (id INTEGER PRIMARY KEY, cp_id TEXT, timestamp TEXT, action TEXT, payload TEXT)''')
conn.commit()

async def handle_client(websocket):
    print("Client connected!")
    try:
        async for message in websocket:
            msg = json.loads(message)
            print("Received:", msg)
            action = msg[2] if len(msg) > 2 else "Unknown"
            cp_id = str(msg[1]) if len(msg) > 1 else "unknown"
            conn.execute("INSERT INTO transactions VALUES (NULL, ?, ?, ?, ?)", 
                        (cp_id, datetime.now().isoformat(), action, json.dumps(msg)))
            conn.commit()
            
            if action == "BootNotification":
                response = [3, msg[1], {"status": "Accepted", "currentTime": datetime.now().isoformat(), "interval": 300}]
                await websocket.send(json.dumps(response))
                print("Sent BootNotification response")
    except Exception as e:
        print("Connection closed:", e)

async def main():
    async with websockets.serve(handle_client, "0.0.0.0", 9000):
        print("🚀 Central System running on ws://0.0.0.0:9000")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
