# Usporedba načina dohvata očitanja kamera


| Način dohvata | Izmjereno trajanje (s) | Broj uspješnih očitanja |
| --- | ---: | ---: |
| Sekvencijalno | 1.904 | 6 |
| Konkurentno, najviše 2 aktivna zahtjeva | 0.959 | 6 |
| Konkurentno, najviše 6 aktivnih zahtjeva | 0.406 | 6 |


# Broj zahtjeva do 404
Server može istovremeno obraditi do 5 zahtjeva sa različitim emailovima.