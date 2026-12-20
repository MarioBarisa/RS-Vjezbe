import time, asyncio

from notifications.models import Notifications

obavijesti = [
    {
        "korisnik": "Ana",
        "poruka": "Nova narudzba",
        "trajanje": 2,
        "aktivna": True
    },
    {
        "korisnik": "Marko",
        "poruka": "Narudzba poslana",
        "trajanje": 3,
        "aktivna": True
    },
    {
        "korisnik": "Ivan",
        "poruka": "Promjena lozinke",
        "trajanje": 1,
        "aktivna": False
    },
    {
        "korisnik": "Petra",
        "poruka": "Nova poruka",
        "trajanje": 1,
        "aktivna": True
    }
]

def send_notifications(notification: Notifications):
    print(f"Početak slanja: {notification.poruka}")
    time.sleep(notification.trajanje)
    print(f"Poruka {notification.poruka} poslana")
    return notification.korisnik

async def async_send_notifications(notification: Notifications):
    print(f"Početak slanja: {notification.poruka}")
    await asyncio.sleep(notification.trajanje)
    print(f"Poruka {notification.poruka} poslana")
    return notification.korisnik



async def main():
    aktivne = list(filter(lambda obv: obv["aktivna"], obavijesti))
    notifications =[
        Notifications(a["korisnik"], a["poruka"], a["trajanje"], a["aktivna"])
        for a in aktivne]

    imena_aktivni = list(map(lambda noti: noti.korisnik, filter( lambda noti: noti.aktivna, notifications)))
    dugo_trajanje = any(noti.trajanje>=2 for noti in notifications)

    t1=time.perf_counter()
    for n in notifications:
        send_notifications(n)
    t2 = time.perf_counter()
    print(f"Vrijeme izvođenja SEKVENCIJALNO {t2 - t1:.2f} sekunde")

    t1=time.perf_counter()
    await asyncio.gather(*[async_send_notifications(noti) for noti in notifications])
    t2=time.perf_counter()
    print(f"Vrijeme izvođenja ASINKRONO {t2 - t1:.2f} sekunde")


    print(imena_aktivni, dugo_trajanje)


if __name__ == '__main__':
    asyncio.run(main())


