import asyncio
import time

def send_sms(message: str, phone_number: int):
    print(f"Primljena poruka:{message} te je poslana na broj: {phone_number}")
    time.sleep(2)
    print(f"Poruka uspješno poslana.")

def main():
    t1=time.perf_counter()
    send_sms("Poruka 1", 1)
    send_sms("Poruka 2", 2)
    send_sms("Poruka 3", 3)
    t2 = time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")

if __name__ == '__main__':
     main()