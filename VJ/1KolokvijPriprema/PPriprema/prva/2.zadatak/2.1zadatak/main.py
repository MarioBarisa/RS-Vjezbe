import time, asyncio, aiohttp

BASE_URL='https://catfact.ninja/fact'

async def fetch_fact(session, request_id: int):
        async with session.get(BASE_URL) as session:
            try:
                session.raise_for_status()
                return await session.json()
            except aiohttp.ClientError as e:
                print(f"Error! {e}")
                return None

async def main():
    t1=time.perf_counter()
    async with aiohttp.ClientSession() as session:
        facts = await asyncio.gather(*[(fetch_fact(session, i)) for i in range(0, 5)])
        avg_len=[]
        for f in facts:
            print(f["fact"])
            avg_len.append(f["length"])
        print(f"AVG dužina: {sum(avg_len)/len(avg_len)}")
    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")


if __name__ == '__main__':
    asyncio.run(main())