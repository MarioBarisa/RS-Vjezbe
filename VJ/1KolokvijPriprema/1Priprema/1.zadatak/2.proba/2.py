import asyncio, time

async def async_send_sms(message: str, phone_number: str):
    print(f"Primljena poruka {message}, za broj {phone_number}")
    await asyncio.sleep(2)
    print(f"Poruka: {message} poslana!")

async def main():
    t1=time.perf_counter()
    await asyncio.gather(*[async_send_sms(f"Poruka {i}", f"{i}") for i in range(1, 4)])
    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")

    t1=time.perf_counter()
    zadaci = [asyncio.create_task(async_send_sms(f"Poruka {i}", f"{i}")) for i in range(1, 4)]
    for task in zadaci:
        await task
    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")

if __name__ == '__main__':
    asyncio.run(main())

