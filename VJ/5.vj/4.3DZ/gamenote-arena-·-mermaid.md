flowchart TD
    subgraph CLIENT["Vanjski klijent"]
        App["Gamenote Arena app<br/>Kapetan ekipe Wolfpack<br/>ekipaId: 42 · turnirId: 7"]
    end

    subgraph PRIJAVA["PrijavaServis · koordinacija prijave i statusa"]
        PrijavaAPI["PrijavaServis<br/>HTTP API"]
        PrijavaDB[("prijave.db<br/>prijave: id, ekipaId, turnirId,<br/>rezervacijaId, status<br/>samo ovaj servis · lokalni SQL")]
        SelfContained["Samostalna operacija<br/>GET /prijave/105 → 200 OK<br/>status: POTVRĐENA · rezervacijaId: 91<br/>Radi bez EkipaServisa, TurnirServisa i RezervacijaServisa.<br/>Lokalni podaci: ekipaId, turnirId, rezervacijaId i status"]
        PrijavaAPI ---|lokalni SQL| PrijavaDB
        PrijavaAPI --- SelfContained
    end

    subgraph EKIPA["EkipaServis · ekipe, članovi i kapetan"]
        EkipaAPI["EkipaServis<br/>HTTP API"]
        EkipaDB[("ekipe.db<br/>ekipe: id, naziv, kapetanId<br/>članovi: ekipaId, korisnikId<br/>samo ovaj servis · lokalni SQL")]
        EkipaAPI ---|lokalni SQL| EkipaDB
    end

    subgraph TURNIR["TurnirServis · turniri, termini i kapacitet"]
        TurnirAPI["TurnirServis<br/>HTTP API"]
        TurnirDB[("turniri.db<br/>turniri: id, naziv, termin<br/>kapacitet, zauzetaMjesta<br/>samo ovaj servis · lokalni SQL")]
        TurnirAPI ---|lokalni SQL| TurnirDB
    end

    subgraph REZERVACIJA["RezervacijaServis · rezervacija mjesta i status potvrde"]
        RezervacijaAPI["RezervacijaServis<br/>HTTP API"]
        RezervacijaDB[("rezervacije.db<br/>rezervacije: id, ekipaId, turnirId, status<br/>samo ovaj servis · lokalni SQL")]
        RezervacijaAPI ---|lokalni SQL| RezervacijaDB
    end

    App -->|"1 · POST /prijave<br/>Odgovor: 201 Created<br/>prijavaId: 105 · status: POTVRĐENA"| PrijavaAPI
    PrijavaAPI -->|"2 · GET /ekipe/42<br/>Odgovor: 200 OK<br/>naziv: Wolfpack · članovi: 5"| EkipaAPI
    PrijavaAPI -->|"3 · GET /turniri/7<br/>Odgovor: 200 OK<br/>Valorant Cup 7 · slobodnaMjesta: 8"| TurnirAPI
    PrijavaAPI -->|"4 · POST /rezervacije<br/>Odgovor: 201 Created<br/>rezervacijaId: 91 · status: POTVRĐENA"| RezervacijaAPI

    classDef api fill:#FFFFFF,stroke:#475569,stroke-width:2px,color:#102A43;
    classDef database fill:#FFFFFF,stroke:#64748B,stroke-width:2px,color:#102A43;
    classDef note fill:#ECFDF5,stroke:#047857,stroke-width:2px,color:#047857;

    class App,PrijavaAPI,EkipaAPI,TurnirAPI,RezervacijaAPI api;
    class PrijavaDB,EkipaDB,TurnirDB,RezervacijaDB database;
    class SelfContained note;

    style CLIENT fill:#EFF6FF,stroke:#2563EB,stroke-width:2px,color:#102A43
    style PRIJAVA fill:#F5F3FF,stroke:#7C3AED,stroke-width:2px,color:#102A43
    style EKIPA fill:#F0F9FF,stroke:#0284C7,stroke-width:2px,color:#102A43
    style TURNIR fill:#FFF7ED,stroke:#EA580C,stroke-width:2px,color:#102A43
    style REZERVACIJA fill:#ECFDF5,stroke:#059669,stroke-width:2px,color:#102A43