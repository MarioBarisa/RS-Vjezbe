import time, asyncio, random

#RS3 Skripta rj


baza_korisnika = [
{'korisnicko_ime': 'mirko123', 'email': 'mirko123@gmail.com'},
{'korisnicko_ime': 'ana_anic', 'email': 'aanic@gmail.com'},
{'korisnicko_ime': 'maja_0x', 'email': 'majaaaaa@gmail.com'},
{'korisnicko_ime': 'zdeslav032', 'email': 'deso032@gmail.com'}
]

baza_lozinka = [
{'korisnicko_ime': 'mirko123', 'lozinka': 'lozinka123'},
{'korisnicko_ime': 'ana_anic', 'lozinka': 'super_teska_lozinka'},
{'korisnicko_ime': 'maja_0x', 'lozinka': 's324SDFfdsj234'},
{'korisnicko_ime': 'zdeslav032', 'lozinka': 'deso123'}
]


#1
async def get_data():
    await asyncio.sleep(3)
    print("Podaci dohvaceni")
    return [num for num in range(1,11)]

#2

async def get_dict():
    await asyncio.sleep(3)
    print("get_dict gotov")
    return [{"name": "Iva"}, {"name": "Iva"}, {"name": "Iva"}]

async def get_dict2():
    await asyncio.sleep(5)
    print("get_dict2 gotov")
    return [{"name": "Iva"}, {"name": "Iva"}, {"name": "Iva"}]


async def autorizacija(username, password):
    await asyncio.sleep(5)
    for user in baza_lozinka:
        if user["korisnicko_ime"]==username:
            return user["lozinka"]==password
    return False

async def autentifikacija(user):
    await asyncio.sleep(3)
    if any(k["korisnicko_ime"]==user["korisnicko_ime"] or k["email"]==user["email"] for k in baza_korisnika):
        auth = await autorizacija(user["korisnicko_ime"], user["lozinka"])
        if auth:
            print("AUTH OK!")
            return None
        else:
            print("AUTH FAILED!")
            return None
    else:
        print(f"Korisnik {user} nije pronađen.")
        return None

async def provjeri_parnost(broj):
    await asyncio.sleep(2)
    if broj%2==0:
        return f"Broj {broj} je paran."
    else:
        return f"Broj {broj} nije paran."


async def secure_data(podaci):
    await  asyncio.sleep(3)
    return {
        "prezime": podaci["prezime"],
        "broj_kratice": hash(podaci["broj_kratice"]),
        "CVV": hash(podaci["CVV"])
    }

async def main_1():
    d = await get_data()

async def main_2():
    await asyncio.gather(get_dict(), get_dict2())

async def main_3():
   await asyncio.gather(autentifikacija({'korisnicko_ime': 'mirko123', 'email': 'mirko123@gmail.com', 'lozinka': 'lozinka123'}), autentifikacija({'korisnicko_ime': 'mirko1233', 'email': 'mirkoq123@gmail.com', 'lozinka': 'lozinka1223'},))

async def main_4():
    lista = [round(random.uniform(1, 100)) for i in range (1, 11)]
    zadaci = [*(asyncio.create_task(provjeri_parnost(i))for i in lista)]
    results = await asyncio.gather(*zadaci)
    print(results)

async def main_5():
    podaci = [
        {
            "prezime": "prezime1",
            "broj_kratice": "prezime1",
            "CVV": "prezime1"
        },
        {
            "prezime": "prezime2",
            "broj_kratice": "prezime2",
            "CVV": "prezime2"
        },
        {
            "prezime": "prezime3",
            "broj_kratice": "prezime3",
            "CVV": "prezime3"
        },
    ]
    zadaci=[asyncio.create_task(secure_data(data))for data in podaci]
    podaci_kriptirani= await asyncio.gather(*zadaci)
    print(podaci_kriptirani)


if __name__ == '__main__':

    t1=time.perf_counter()
    #asyncio.run(main_1())
    #asyncio.run(main_2())
    #asyncio.run(main_3())
    #asyncio.run(main_4())
    asyncio.run(main_5())

    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")

