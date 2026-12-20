import time, asyncio, aiohttp

async def dohvati_kameru( kamera):
    await asyncio.sleep(kamera["vrijeme"])
    if kamera["greska"]:
        raise ConnectionError
    return kamera["brzina"]

async def dohavti_sigurno(kamera):
    try:
        brzina = await asyncio.wait_for(dohvati_kameru(kamera), 1)
        return kamera["id"], f"{brzina} km/h"
    except asyncio.TimeoutError as es:
        return f"Kamera {kamera["id"]} greška: {es}"
    except ConnectionError as es:
        return f"Kamera {kamera["id"]} greška: {es}"

async def main():
    kamere = [
        {"id": 1, "vrijeme": 0.2, "brzina": 48, "greska": False},
        {"id": 2, "vrijeme": 2, "brzina": 65, "greska": False},
        {"id": 3, "vrijeme": 0.1, "brzina": None, "greska": True},
        {"id": 4, "vrijeme": 0.4, "brzina": 52, "greska": False},
    ]

    zadaci = [asyncio.create_task(dohavti_sigurno(cam))for cam in kamere]
    res = await asyncio.gather(*zadaci)
    for r in res:
        print(r)


if __name__ == '__main__':
    asyncio.run(main())

