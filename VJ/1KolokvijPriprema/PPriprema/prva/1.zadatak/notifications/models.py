class Notifications:
    def __init__(self, korisnik: str, poruka: str, trajanje: int, aktivna: bool):
        self.korisnik=korisnik
        self.poruka=poruka
        self.trajanje=trajanje
        self.aktivna=aktivna

    def ispis(self):
        print(f"Korisnik {self.korisnik}, poruka: {self.poruka}")

