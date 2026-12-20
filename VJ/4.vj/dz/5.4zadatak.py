import time, asyncio, aiohttp


semafor = asyncio.Semaphore(3)

async def  obradi_zahtjev(br, semafor, stanje=None):
    async with semafor:
        stanje["aktivni"]+=1
        stanje["max"]=max(stanje["max"], stanje["aktivni"])

        print(f"Obrada zahtjeva br: {br}, trrenutno aktivnih{stanje['aktivni']}")
        try:
            await asyncio.sleep(1)
        finally:
            stanje["aktivni"]-=1

async def main(ogr):
        semafor = asyncio.Semaphore(ogr)
        stanje={"aktivni":0, "max":0}

        t1=time.perf_counter()
        await asyncio.gather(*(obradi_zahtjev(i, semafor, stanje) for i in range(1,9)))
        t2=time.perf_counter()
        print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")
        print("Njaviše zahtjeva", stanje["max"])




if __name__ == '__main__':
    asyncio.run(main(3))
    asyncio.run(main(4))
