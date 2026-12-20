import asyncio, time
from datetime import datetime
import random

senzori = [
    {"id": 1, "trajanje": 0.4},
    {"id": 2, "trajanje": 1.5},
    {"id": 3, "trajanje": 0.6},
    {"id": 4, "trajanje": 0.8}
]

async def fetch_sensor_data(sensor: dict, semfor) -> dict:
    async with semfor:
        print(f"Dohvačanje senzora ID:{sensor["id"]}")
        await asyncio.sleep(sensor["trajanje"])
        temp = random.uniform(15, 40)
        return {
            "sensor_id": sensor["id"],
            "timestamp": datetime.now().isoformat(),
            "temperature": temp,
            "humidity": random.uniform(30, 90),
            "alarm": temp>35
        }

async def main():
    semafor = asyncio.Semaphore(2)
    t1 = time.perf_counter()
    data = await asyncio.gather(*[fetch_sensor_data(senzor, semafor) for senzor in senzori])
    print(data)
    t2 = time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")


if __name__ == '__main__':
    asyncio.run(main())
