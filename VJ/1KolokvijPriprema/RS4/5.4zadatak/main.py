import asyncio

TRAJANJA = {1: 0.8, 2: 0.6, 3: 0.1}

async def dohvati_brzinu(pokusaj):
    await asyncio.sleep(TRAJANJA[pokusaj])
    return 54

async def dohvati_s_ponavljanjem():
    odgoda = 0.5
    for pokusaj in range(1, 4):
        try:
            brzina = await asyncio.wait_for(dohvati_brzinu(pokusaj), 0.3)
            print(f"Pokušaj {pokusaj}: uspjeh, {brzina} km/h")
            return brzina
        except asyncio.TimeoutError:
            print(f"Pokušaj {pokusaj}: timeout")
            if pokusaj < 3:
                print(f"Čekam {odgoda} s prije sljedećeg pokušaja")
                await asyncio.sleep(odgoda)
                odgoda *= 2
    print("Neuspjeh nakon 3 pokušaja")
    return None

async def main():
    print("--- Slučaj 1: treći pokušaj vraća brzinu ---")
    await dohvati_s_ponavljanjem()

    print("\n--- Slučaj 2: treći pokušaj traje 0,8 s ---")
    TRAJANJA[3] = 0.8
    await dohvati_s_ponavljanjem()

if __name__ == '__main__':
    asyncio.run(main())