import asyncio, aiohttp, time


BASE_URL = 'https://catfact.ninja/fact'

async def dohvati_cinjenicu(session, num):
    async with session.get(BASE_URL) as resp:
        if resp.status!=200:
            return None
        else:
            podaci = await resp.json()
            print(f"Broj zahtjeva {num}")
            return num, podaci["fact"], podaci["length"]


async def main():
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*[asyncio.create_task(dohvati_cinjenicu(session, num)) for num in range(1, 6)])
        print(results)
        long_fact='a'
        long_fact_num=0
        for res in results:
            if len(res[1])>len(long_fact):
                long_fact=res[1]
                long_fact_num=res[0]
        print(f"Najdulji fact je {long_fact} sa ID:{long_fact_num}")



if __name__ == '__main__':
    asyncio.run(main())
