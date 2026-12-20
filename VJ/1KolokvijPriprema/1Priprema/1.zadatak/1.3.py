import asyncio
import time
from asyncio import Semaphore


async def async_send_sms(message: str, phone_number: int, Semafor):
    async with Semafor:
        print(f"Primljena poruka: {message} te je poslana na broj: {phone_number}")
        await asyncio.sleep(2)
        print(f"Poruka uspješno poslana.")

async def main():
    semafor = asyncio.Semaphore(2)
    t1 = time.perf_counter()
    zadaci = [async_send_sms(f"Poruka {i}", i, semafor) for i in range(1, 4)]

    await asyncio.gather(*zadaci)

    t2 = time.perf_counter()
    print(f"SEMAFOR Vrijeme izvođenja {t2 - t1:.2f} sekunde")


if __name__ == '__main__':
    asyncio.run(main())

