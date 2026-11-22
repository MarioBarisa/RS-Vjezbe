import time, asyncio, aiohttp

URL = "https://catfact.ninja/fact"

async def main():
    result = ""
    najduzi_fact=""
    for i in range(5):
       async with aiohttp.ClientSession() as session:
           async with session.get(url=URL) as response:
               await dohvati_cinjenicu(response, i)
               tmp= await response.json()
               if len(tmp["fact"])>len(najduzi_fact):
                result= await dohvati_cinjenicu(response, i)
                najduzi_fact=tmp["fact"]
    return result, najduzi_fact

async def dohvati_cinjenicu(response, broj_zahtjeva):
            if response.status != 200:
                print(f"Zaahtjeb broj {broj_zahtjeva} nije prošao.")
                return None
            result = await response.json()
            fact = result["fact"]
            length = result["length"]
            print(f"BR: {broj_zahtjeva+1}, Fact: {fact}, Len: {length}.")
            return f"BR: {broj_zahtjeva}, Fact: {fact}, Len: {length}."

if __name__ == '__main__':
   result, fact = asyncio.run(main())
   print(result)
   print(f"NAJDUŽI FACT JE: {fact}")


