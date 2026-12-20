import asyncio, time

async def async_send_sms(Semaphore, msg: str, phone: str):
    async with Semaphore:
        print(f"Poruka {msg} primljena")
        await asyncio.sleep(2)
        print(f"Poruka {msg} poslana na {phone}")

async def main():
    semafor = asyncio.Semaphore(2)
    t1=time.perf_counter()
    await asyncio.gather(*[async_send_sms(semafor, f"{i}", f"{i}") for i in range(1,4)])
    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")

if __name__ == '__main__':
    asyncio.run(main())