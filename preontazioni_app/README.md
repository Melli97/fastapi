# Booking App (FastAPI + SQLAlchemy + Pytest)

Applicazione backend costruita con **FastAPI** e **SQLAlchemy** per la gestione delle prenotazioni, corredata da una suite di test automatizzati con **`pytest`** e **`TestClient`** isolata su un database SQLite dedicato ai test.

---

## Struttura del progetto

```text
preontazioni_app/
├── main.py              # Entry point dell'app FastAPI e registrazione dei router
├── database.py          # Configurazione engine, SessionLocal, Base e dipendenza get_db
├── models.py            # Modelli ORM SQLAlchemy (es. BookingDB)
├── schemas.py           # Schemi Pydantic per validazione input e serializzazione output
├── utils.py             # Setup ambiente di test, override DB, TestClient, fixture e helper di pulizia
└── test/
    ├── test_main.py     # Test di integrità app, registrazione rotte e raggiungibilità endpoint
    └── test_routes.py   # Test funzionali sulle rotte delle prenotazioni e gestione casi d'errore
```

---

## Requisiti e installazione

1. **Apri la cartella del progetto** e posiziona il terminale nella root (`preontazioni_app/`):

   ```bash
   cd preontazioni_app
   ```

2. **(Consigliato) Attiva il tuo ambiente virtuale** e installa le dipendenze principali:

   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic pytest httpx
   ```

   

---

## Avvio dell'applicazione

Per avviare il server in sviluppo dalla cartella principale del progetto:

```bash
uvicorn main:app --reload
```

- **API**: `http://127.0.0.1:8000`
- **Documentazione interattiva (Swagger UI)**: `http://127.0.0.1:8000/docs`


---

## Endpoint principali

| Metodo | Endpoint | Descrizione |
| :--- | :--- | :--- |
| `GET` | `/bookings` | Recupera l'elenco delle prenotazioni |
| `POST` | `/bookings` | Crea una nuova prenotazione |
| `DELETE` | `/bookings/{booking_id}` | Elimina una prenotazione tramite ID |

---

## Architettura e funzionamento dei test

La suite di test è progettata per **non toccare il database reale** e per **mantenere l'isolamento tra i test**:

- **`utils.py` (nella root del progetto)**:
  - Configura il database di test (`sqlite:///./test_bookings.db`) con `StaticPool` e crea le tabelle tramite `Base.metadata.create_all(bind=engine)`.
  - Sovrascrive `get_db` tramite `app.dependency_overrides[get_db] = override_get_db` ed espone `client = TestClient(app)`.
  - Fornisce la fixture `@pytest.fixture def test_booking()` che inserisce una prenotazione di esempio prima del test e ripulisce la tabella `bookings` al termine (`DELETE FROM bookings;`).
  - Espone `clear_bookings_table()` per ripulire i record creati direttamente durante i test senza fixture.
- **`test/test_main.py`**:
  - Verifica il titolo dell'applicazione (`Booking App`), la presenza delle rotte `/bookings` e `/bookings/{booking_id}` in `app.routes` e che `GET /bookings` non restituisca `404`.
- **`test/test_routes.py`**:
  - Verifica lista vuota (`GET /bookings` -> `200`, `[]`), lista con prenotazione esistente tramite `test_booking`, creazione prenotazione (`POST /bookings`) con pulizia finale in `try ... finally`, eliminazione prenotazione (`DELETE /bookings/{booking_id}`) e gestione ID inesistente (`404 Not Found`).

---

## Esecuzione dei test

Lancia sempre i test dalla **cartella principale del progetto** usando `python -m pytest` (così la root del progetto è inclusa correttamente in `sys.path`):

```bash
python -m pytest
```

---

## Note operative e buone pratiche

- **Pulizia dati**: i test che creano record tramite `POST` senza `test_booking` utilizzano `clear_bookings_table()` in un blocco `finally` per evitare che dati residui influenzino i test successivi.
