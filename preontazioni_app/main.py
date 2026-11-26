from fastapi import FastAPI

from database import Base, engine
from routes import router as bookings_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Booking App")
app.include_router(bookings_router)


# =====================================================================
# NOTE SU main.py
# =====================================================================

# Base.metadata.create_all(bind=engine):
# Controlla se il file bookings.db e la tabella bookings esistono
# all'avvio dell'app; se non ci sono, li crea automaticamente.

# app = FastAPI(title="Booking App"):
# Crea l'istanza principale dell'applicazione FastAPI.

# app.include_router(bookings_router):
# Collega all'app principale tutte le rotte definite in routes.py,
# mantenendo main.py snello e pronto ad accogliere altri router in futuro.