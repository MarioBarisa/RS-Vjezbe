import asyncio, aiohttp, time

async def poslaji_zahtjev(kamera_id, trajanje):
    print(f"Oznaka kamere ", kamera_id)
    await asyncio.sleep(trajanje)
    print(f"Oznaka kamere ", kamera_id)
    return kamera_id

async def main():
    kamere = [(1,1), (2,2), (3,3)]
    t1=time.perf_counter()
    k1 = await asyncio.create_task(poslaji_zahtjev(1,1))
    k2 = await asyncio.create_task(poslaji_zahtjev(2,2))
    k3 = await  asyncio.create_task(poslaji_zahtjev(3,3))
    t2=time.perf_counter()
    print(f"Sekvencijalo izvođenje {t2 - t1:.2f} sekunde")

    t1=time.perf_counter()
    results = await asyncio.gather(*(poslaji_zahtjev(id, trjanje) for id, trjanje in kamere))
    t2=time.perf_counter()
    print(f"Konkurentno izvođenja {t2 - t1:.2f} sekunde")

if __name__ == '__main__':
    asyncio.run(main())


