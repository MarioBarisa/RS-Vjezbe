import time


def send_sms(message: str, phone_number: str):
    print(f"Zaprimljena poruka {message} za broj {phone_number}")
    time.sleep(2)
    print(f"Poruka str: {message} poslana")

def main():
    send_sms("Poruka 1", "1")
    send_sms("Poruka 2", "2")
    send_sms("Poruka 3", "3")

if __name__ == '__main__':
    t1=time.perf_counter()
    main()
    t2=time.perf_counter()
    print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")
