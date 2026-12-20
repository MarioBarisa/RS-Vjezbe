import asyncio
import time

async def async_send_sms(message: str, phone_number: int):
    print(f"Primljena poruka:{message} te je poslana na broj: {phone_number}")
    await asyncio.sleep(2)
    print(f"Poruka uspješno poslana.")

async def main():
    t1=time.perf_counter()
    await asyncio.gather(async_send_sms("Poruka 1", 1), async_send_sms("Poruka 2", 2), async_send_sms("Poruka 3", 3))
    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")

    t1=time.perf_counter()
    zadaci = [
        asyncio.create_task(async_send_sms("Poruka 1", 1)),
        asyncio.create_task(async_send_sms("Poruka 2", 2)),
        asyncio.create_task(async_send_sms("Poruka 3", 3)),
    ]

    await asyncio.wait(zadaci)

    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")


if __name__ == '__main__':
    asyncio.run(main())

