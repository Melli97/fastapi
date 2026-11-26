from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./bookings.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =====================================================================
# NOTE SU database.py
# =====================================================================

# DATABASE_URL:
# Dice a Python di creare (o usare) un file chiamato bookings.db
# direttamente nella cartella del progetto.

# engine:
# È il motore che collega Python a SQLite. check_same_thread=False è
# un'impostazione tecnica necessaria in FastAPI perché più richieste
# possono leggere o scrivere sul database contemporaneamente.

# SessionLocal:
# È la "fabbrica" che creerà una connessione temporanea al database
# ogni volta che un utente chiama una rotta API.

# Base:
# È la classe base da cui erediterà la tabella BookingDB in models.py.

# get_db():
# Apre una sessione col database quando arriva una richiesta HTTP e la
# chiude automaticamente alla fine (finally: db.close()), anche se si
# verifica un errore. Averla qui facilita l'override nei test con pytest.