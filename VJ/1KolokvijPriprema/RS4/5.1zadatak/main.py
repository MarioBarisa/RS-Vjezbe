import asyncio, time

async def posalji_zahtjev(kamera_id, trajanje):
    print(f"Oznaka kamere: {kamera_id}")
    await asyncio.sleep(trajanje)
    return f"Oznaka kamere: {kamera_id}"

kamere = [
    {"kamera_id": 1,
     "trajanje": 3},
    {"kamera_id": 2,
     "trajanje": 1},
    {"kamera_id": 3,
     "trajanje": 2},
]

async def main():
    t1=time.perf_counter()

    for cam in kamere:
      await  asyncio.create_task(posalji_zahtjev(cam["kamera_id"], cam["trajanje"]))

    t2=time.perf_counter()
    print(f"Vrijeme SEKVENCIJALNO izvođenja {t2 - t1:.2f} sekunde")

    t1 = time.perf_counter()

    tasks = [asyncio.create_task(posalji_zahtjev(cam["kamera_id"], cam["trajanje"])) for cam in kamere]
    await asyncio.gather(*tasks)
    t2 = time.perf_counter()
    print(f"Vrijeme KONKURENTO izvođenja {t2 - t1:.2f} sekunde")

if __name__ == '__main__':
    asyncio.run(main())
