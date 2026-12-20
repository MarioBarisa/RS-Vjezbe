import time, asyncio, aiohttp

async def dohvat_kamere(id):
    match id:
        case 1:
            await asyncio.sleep(0.2)
            return 48
        case 2:
            await asyncio.sleep(2)
            return 65
        case 3:
            await asyncio.sleep(0.1)
            raise ConnectionError(f"Kamera {id} nije dostupna.")
        case 4:
            await asyncio.sleep(0.4)
            return 53

async def main():
    kamere=[1,2,3,4]

    results = await asyncio.gather(*(dohvat_kamere(id) for id in kamere), return_exceptions=True)
    #print(results, sep="\n")

    parovi = []
    prosjek=0
    dobre_kamere=0
    for id, rezultat in zip(kamere, results):
        if isinstance(rezultat, Exception):
            parovi.append((id, None))
        else:
            parovi.append((id, rezultat))
            prosjek+=rezultat
            dobre_kamere = dobre_kamere + 1

    print(parovi)
    print(f"Prosječna brzina je:{prosjek/dobre_kamere}")


if __name__ == '__main__':
    asyncio.run(main())