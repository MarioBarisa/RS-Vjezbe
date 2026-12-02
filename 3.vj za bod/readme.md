# Usporedba načina dohvata očitanja kamera


| Način dohvata | Izmjereno trajanje (s) | Broj uspješnih očitanja |
| --- | ---: | ---: |
| Sekvencijalno | 1.904 | 6 |
| Konkurentno, najviše 2 aktivna zahtjeva | 0.959 | 6 |
| Konkurentno, najviše 6 aktivnih zahtjeva | 0.406 | 6 |


# Broj zahtjeva do 404
Server može istovremeno obraditi do 5 zahtjeva sa različitim emailovima.


# 2. zadatak

- Zadatak 3: Za kameru RO-02 u scenariju poteskoce, uz timeout od 1 s, sva tri pokušaja završila su istekom vremena čekanja. Prije drugog pokušaja klijent je čekao 0,5 s, a prije trećeg 1 s koristeći asyncio.sleep(). Nakon trećeg pokušaja dohvat je prekinut.
- Zadatak 4: Poslan je jedan skup od 160 konkurentnih zahtjeva u scenariju normalno, koristeći vlastiti studentski JWT. U ovom pokusu 135 odgovora imalo je status 200, a 25 status 429. Zaglavlje Retry-After uz odgovore 429 imalo je vrijednost 30, odnosno 30 sekundi. Drugih HTTP statusa nije bilo.
- Zadatak 5: Poslano je 160 konkurentnih zahtjeva u scenariju normalno. U prvom pokušaju 120 zahtjeva vratilo je HTTP 200, a 40 HTTP 429. Zaglavlje Retry-After iznosilo je 30 sekundi. Nakon automatskog čekanja i ponavljanja svih 40 odbijenih zahtjeva uspjelo je u drugom pokušaju.