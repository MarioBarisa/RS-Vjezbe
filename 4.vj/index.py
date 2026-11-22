import asyncio
import aiohttp
import requests
import time


"""response = requests.get("https://catfact.ninja/fact") # HTTP GET-zahtjev
print(response.text) # ispis tijela HTTP-odgovora"""

URL="https://catfact.ninja/fact"


async def get_cat_fact(session):
    result = await session.get(URL)
    data = await result.json()
    print(f"Cat fact acquired.")
    return data["fact"]

async def print_cat_fact(num):
     async with aiohttp.ClientSession() as session:
         for n in range(num):
             cat_fact = await get_cat_fact(session)
             print(cat_fact)



if __name__ == '__main__':
    t1=time.perf_counter()
    asyncio.run(print_cat_fact(3))
    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")
