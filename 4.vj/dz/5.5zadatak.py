import asyncio
from pickle import GLOBAL

#jako loše objašnjeni zadaci, klijent je spreman čekati 0.3 sec ali timeout je 0.5???

treci_wait = 0.1
async def dohvati_brzinu(pokusaj):
    match pokusaj:
        case 1:
            await asyncio.sleep(0.8)
            return 54
        case 2:
            await asyncio.sleep(0.6)
            return 54
        case 3:
            await asyncio.sleep(treci_wait)
            return 54

async def dohvati_s_ponavljanjem():
    odgoda = 0.5
    for i in range(1,4):
        try:
            speed = await asyncio.wait_for(dohvati_brzinu(i), timeout=0.3)
            print(f"Pokušaj: {i}, brzina: {speed}kmh")
        except asyncio.TimeoutError:
            print(f"{i} - Timeout")
            if i==3:
                print("Neuspjeh")
                return None
            print(f"Čekam {odgoda}.")
            await asyncio.sleep(odgoda)
            odgoda*=2




async def main():
    global treci_wait
    print(await dohvati_s_ponavljanjem())
    treci_wait=0.8
    print(await dohvati_s_ponavljanjem())

if __name__ == '__main__':

    asyncio.run(main())