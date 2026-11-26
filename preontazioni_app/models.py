from sqlalchemy import Column, Integer, String, DateTime, Boolean
from database import Base

# 2. MODELLO DELLA TABELLA NEL DATABASE
class BookingDB(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)  # Nome del cliente
    service_name = Column(String, nullable=False)   # Cosa prenota (es. "Campo 1")
    start_time = Column(DateTime, nullable=False)   # Data e ora inizio
    end_time = Column(DateTime, nullable=False)     # Data e ora fine
    confirmed = Column(Boolean, default=True)       # True = Attiva, False = Annullata

# =====================================================================
# NOTE SU models.py
# =====================================================================

# from database import Base:
# Importa Base da database.py così BookingDB viene registrato sotto la
# stessa metadata di SQLAlchemy.

# __tablename__ = "bookings":
# È il nome reale della tabella che verrà creata dentro il file
# SQLite bookings.db.

# id:
# Numero progressivo univoco generato automaticamente dal database
# (1, 2, 3...).

# customer_name e service_name:
# Testo obbligatorio (nullable=False) per sapere chi prenota e cosa
# sta prenotando.

# start_time e end_time:
# Date e orari esatti di inizio e fine della prenotazione (DateTime).

# confirmed:
# Valore vero o falso (Boolean). Parte da True quando crei la
# prenotazione e diventa False se la annulli.

# Niente create_all qui dentro:
# Lasciare Base.metadata.create_all(bind=engine) fuori da models.py
# evita di creare o toccare per sbaglio bookings.db quando si importano
# i modelli nei test.