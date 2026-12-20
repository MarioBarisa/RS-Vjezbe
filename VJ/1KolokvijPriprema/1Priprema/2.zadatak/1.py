import time, asyncio, datetime
import random
from email.utils import specialsre

RAZMAK_CIKLUSA = 5
TRAJANJE_SIMULACIJE = 30

async def get_rover_data(rover_name: str):
    await asyncio.sleep(0.5+random.uniform(0.1, 2))
    return {
        "rover_name": rover_name,
        "timestamp": datetime.datetime.now().isoformat(),
        "temperature": random.uniform(-80, 0),
        "wind_speed": random.uniform(20,0),
        "alien_signal": random.random() <= 0.2
    }


async def main():
    spremljeno = []
    t1=time.perf_counter()

    for ciklus, t in enumerate(range(0, TRAJANJE_SIMULACIJE, RAZMAK_CIKLUSA), start=1):
        delay = t- (time.perf_counter()-t1) #delay do planiranog starta
        if delay>0:
            await asyncio.sleep(delay)

        tasks = [asyncio.create_task(get_rover_data("Curiosity")),asyncio.create_task(get_rover_data("Perseverance"))]
        recived =[]

        for t in asyncio.as_completed(tasks):
            odgovor = await t
            odgovor["ciklus"]=ciklus
            spremljeno.append(odgovor)
            recived.append(odgovor)

        if recived:
            tmp = sum(odgovor["temperature"] for odgovor in recived)/len(recived)
            vjetar=sum(odgovor["wind_speed"] for odgovor in recived)/len(recived)
            print(f"Ciklus: {ciklus}: temp: {tmp:.2f}, vjetar: {vjetar:.2f}, alien: {any(odgovor["alien_signal"]for odgovor in recived)}")
        else:
            print(f"Ciklus {ciklus} nema podataka.")

        print("Sva očitanja:")
        for odg in spremljeno:
            print(odg)


if __name__ == '__main__':
    asyncio.run(main())