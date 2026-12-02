import aiohttp
import asyncio
from time import perf_counter
from getpass import getpass

from aiohttp import ClientSession

BASE_URL='https://fipubot.unipu.hr/rs3/'
EMAIL="mbarisa@unipu.hr"
PASS="DHJGDS"
JWT='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJtYmFyaXNhQHVuaXB1LmhyIiwiaXNzIjoicnMta2FtZXJlIiwiYXVkIjoia2FtZXJlLWFwaSIsImlhdCI6MTc5NjIxNTIyMSwiZXhwIjoxNzk2MjE4ODIxfQ.nHnlY4h1Se0ErwjXy-a9DpLcjiaW9OcS5GsXPWciXGg'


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

async def zadatak2retry(url, session, paramsCam, timeout=1, statistika=None):
    cekanje = 0
    for pokusaj in range(1, 4):
        if pokusaj > 1:
            print(f"Prije pokušaja {pokusaj}: čekanje {cekanje} s")
            await asyncio.sleep(cekanje)

        print(f"Pokušaj {pokusaj}")
        params = {**paramsCam, "pokusaj": pokusaj}
        try:
            async with session.get(
                url,
                params=params,
                timeout=aiohttp.ClientTimeout(total=timeout),
            ) as response:
                print(f"pokusaj={pokusaj}: HTTP {response.status}")
                if pokusaj == 1 and statistika is not None:
                    statistika["prvi_status"] = response.status
                    statistika["retry_after"] = response.headers.get("Retry-After")
                if response.status == 429:
                    if pokusaj < 3:
                        cekanje = float(response.headers["Retry-After"])
                    continue
                if response.status == 503:
                    cekanje = 0.5 * 2 ** (pokusaj - 1)
                    continue
                response.raise_for_status()
                return await response.json()
        except asyncio.TimeoutError:
            print(f"pokusaj={pokusaj}: isteklo vrijeme čekanja")
            cekanje = 0.5 * 2 ** (pokusaj - 1)
    raise RuntimeError("Dohvat nije uspio nakon tri pokušaja.")

async def zadatak2():
    id_cam = "RO-02"
    url = f"{BASE_URL}kamere/{id_cam}/ocitanje"
    async with aiohttp.ClientSession(
        headers={"Authorization": f"Bearer {JWT}"},
        connector=aiohttp.TCPConnector(limit=160),
        timeout=aiohttp.ClientTimeout(total=10),
    ) as session:
        print("Zadatak 3: RO-02, poteskoce, timeout 1 s")
        try:
            ocitanje = await zadatak2retry(
                url,
                session,
                {"interval": "jutro", "scenarij": "poteskoce"},
            )
            print(ocitanje)
        except RuntimeError as error:
            print(error)

        print("\nZadatak 4: 160 konkurentnih zahtjeva, normalno")

        async def dohvati_status():
            async with session.get(
                url,
                params={"interval": "jutro", "scenarij": "normalno", "pokusaj": 1},
            ) as response:
                return response.status, response.headers.get("Retry-After")

        rezultati = await asyncio.gather(
            *(dohvati_status() for _ in range(160))
        )
        print("HTTP 200:", sum(status == 200 for status, _ in rezultati))
        print("HTTP 429:", sum(status == 429 for status, _ in rezultati))
        print("Ostali statusi:", sorted({status for status, _ in rezultati if status not in (200, 429)}))
        retry_after = {zaglavlje for status, zaglavlje in rezultati if status == 429}
        print("Retry-After za HTTP 429:", retry_after)



# zadatak 2 podzadatak 5.
async def zadatak5():
    url = f"{BASE_URL}kamere/RO-02/ocitanje"
    async with aiohttp.ClientSession(
        headers={"Authorization": f"Bearer {JWT}"},
        connector=aiohttp.TCPConnector(limit=160),
    ) as session:
        async def dohvati():
            statistika = {"prvi_status": None, "uspjeh": False}
            try:
                await zadatak2retry(
                    url,
                    session,
                    {"interval": "jutro", "scenarij": "normalno"},
                    timeout=10,
                    statistika=statistika,
                )
                statistika["uspjeh"] = True
            except RuntimeError as error:
                print(error)
            return statistika

        rezultati = await asyncio.gather(*(dohvati() for _ in range(160)))
        print("\nZadatak 5 — rezultati:")
        print("Prvi pokušaj HTTP 200:", sum(r["prvi_status"] == 200 for r in rezultati))
        print("Prvi pokušaj HTTP 429:", sum(r["prvi_status"] == 429 for r in rezultati))
        print("Retry-After:", {r["retry_after"] for r in rezultati if r["prvi_status"] == 429})
        print("Odbijeni zahtjevi koji su naknadno uspjeli:", sum(
            r["prvi_status"] == 429 and r["uspjeh"] for r in rezultati
        ))


if __name__ == '__main__':
    asyncio.run(zadatak5())
