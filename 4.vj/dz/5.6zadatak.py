import time, asyncio, aiohttp

URL = "https://catfact.ninja/fact"

SIMULATION = True

class TempError(Exception):
    pass

class PermanentError(Exception):
    def __init__(self, status):
        self.status = status

async def dohvati_cinjenicu(session, broj_zahtjeva, pokusaj):
    if SIMULATION:
        if broj_zahtjeva == 2 and pokusaj==1:
            await asyncio.sleep(3)
        else:
            await asyncio.sleep(0.2)
        if broj_zahtjeva==5:
            raise TempError()
        return f"simulation fact: {broj_zahtjeva}"
    else:
        async with session.get(url=URL) as response:
            if response.status == 503:
                raise TempError()
            if response.status != 200:
                raise PermanentError(response.status)
            result = await response.json()
            return result["fact"]



async def dohvati_s_ponavljanjem(session, broj_zahtjeva, semafor):
    delay = [0.5, 1]
    razlog=""
    for retry in range(1,4):
        try:
            async with semafor:
                fact = await asyncio.wait_for(dohvati_cinjenicu(session, broj_zahtjeva, retry), timeout=2)
                print(f"BR: {broj_zahtjeva}, Fact {fact}")
                return broj_zahtjeva, retry, fact, None
        except asyncio.TimeoutError:
            razlog="timeout"
        except TempError:
            razlog="503"
        except PermanentError as e:
            return broj_zahtjeva, retry, None, f"Status: {e}"
        if retry < 3:
            await  asyncio.sleep(delay[retry-1])
        return broj_zahtjeva, 3, None, f"Status: {razlog} nakon 3 pokušaja"

async def main():
    semafor = asyncio.Semaphore(3)
    async with aiohttp.ClientSession() as session:
        rezultati = await asyncio.gather(
            *(dohvati_s_ponavljanjem(session, i, semafor) for i in range(1, 9))
        )

    uspjesni = 0
    neuspjesni = 0
    ukupno_pokusaja = 0
    for broj, pokusaja, fact, razlog in rezultati:
        ukupno_pokusaja += pokusaja
        if fact is not None:
            uspjesni += 1
            print(f"Zahtjev {broj} | pokušaja: {pokusaja} | {fact}")
        else:
            neuspjesni += 1
            print(f"Zahtjev {broj} | pokušaja: {pokusaja} | NEUSPJEH: {razlog}")

    print(f"\nDohvaćeno: {uspjesni}, neuspješnih: {neuspjesni}, "
          f"ukupno pokušaja: {ukupno_pokusaja}")




if __name__ == '__main__':
    asyncio.run(main())


