import aiohttp
import asyncio
from time import perf_counter
from getpass import getpass

from aiohttp import ClientSession

BASE_URL='http://10.111.1.161:8000/'
EMAIL="mbarisa@unipu.hr"
PASS=""


async def get_health():
    async with aiohttp.ClientSession() as session:
        async with session.get(url=BASE_URL + 'health') as response:
            if response.status == 200:
                print("Povezan sa serverom")
            else:
                print("Client nije povezan!")

async def register(unipu_email):
    async with aiohttp.ClientSession() as session:
        async with session.post(
            BASE_URL + 'auth/register',
            json={"unipu_email": unipu_email}
        ) as response:
            print(await response.json())



async def login(unipu_email, lozinka):
    async with aiohttp.ClientSession() as session:
        async with session.post(
            BASE_URL + 'auth/login',
            json={"unipu_email": unipu_email, "lozinka": lozinka}
        ) as response:
            if response.status == 401:
                print(await response.json())
            if response.status >= 400:
                print(await response.json())
            response.raise_for_status()
            response.raise_for_status()
            podaci = await response.json()
            return podaci["access_token"]

async def get_kamere(session):
    async with session.get(BASE_URL + 'kamere') as response:
        response.raise_for_status()
        return await response.json()


async def get_ocitanje(session, kamera, interval):
    id_cam = kamera["kamera_id"]
    url = f"{BASE_URL}kamere/{id_cam}/ocitanje"
    try:
        async with session.get(url, params={"interval": interval}) as response:
            response.raise_for_status()
            return await response.json()
    except (aiohttp.ClientError, asyncio.TimeoutError) as error:
        return {"greska": str(error), "kamera_id": id_cam}


async def get_kamere_ocitanje(session, kamere, interval, ogranicenje=None):
    async def ograniceni_dohvat(kamera):
        async with semaphore:
            return await get_ocitanje(session, kamera, interval)

    if ogranicenje is not None:
        semaphore = asyncio.Semaphore(ogranicenje)


    pocetak = perf_counter()
    if ogranicenje is None:
        ocitanja = []
        for kamera in kamere:
            ocitanja.append(await get_ocitanje(session, kamera, interval))
    else:
        ocitanja = await asyncio.gather(
            *(ograniceni_dohvat(kamera) for kamera in kamere)
        )
    trajanje = perf_counter() - pocetak

    uspjesnih = sum("greska" not in ocitanje for ocitanje in ocitanja)
    for ocitanje in ocitanja:
        print(ocitanje)
    return trajanje, uspjesnih

async def main():
    nacini = [
        ("Sekvencijalno", None),
        ("Konkurentno, najviše 2 aktivna zahtjeva", 2),
        ("Konkurentno, najviše 6 aktivnih zahtjeva", 6),
    ]
    rezultati = []
    async with aiohttp.ClientSession(
        headers={"Authorization": f"Bearer {JWT}"},
        timeout=aiohttp.ClientTimeout(total=60),
    ) as session:
        kamere = await get_kamere(session)
        for naziv, ogranicenje in nacini:
            trajanje, uspjesnih = await get_kamere_ocitanje(
                session, kamere, "jutro", ogranicenje
            )
            rezultati.append((naziv, trajanje, uspjesnih))

    print("\n| Način dohvata | Izmjereno trajanje (s) | Broj uspješnih očitanja |")
    for naziv, trajanje, uspjesnih in rezultati:
        print(f"| {naziv} | {trajanje:.3f} | {uspjesnih} |")


#Zadatak 2

async def zadatak2():
   # async with aiohttp.ClientSession() as session:
    pass



if __name__ == '__main__':
    asyncio.run(main())