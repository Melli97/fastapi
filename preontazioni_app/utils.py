from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app
from models import BookingDB

# ==========================================
# CONFIGURAZIONE DATABASE DI TEST
# ==========================================
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_bookings.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Crea le tabelle sul database di test
Base.metadata.create_all(bind=engine)


# ==========================================
# OVERRIDE DIPENDENZE E CLIENT
# ==========================================
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


# ==========================================
# FIXTURE PRENOTAZIONE DI ESEMPIO
# ==========================================
@pytest.fixture
def test_booking():
    start = datetime(2026, 12, 10, 10, 0)
    booking = BookingDB(
        customer_name="Mario Rossi",
        service_name="Consulenza",
        start_time=start,
        end_time=start + timedelta(hours=1),
        confirmed=False,
    )

    db = TestingSessionLocal()
    db.add(booking)
    db.commit()
    db.refresh(booking)
    db.close()

    yield booking

    # Pulizia dopo il test per non lasciare dati residui
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM bookings;"))
        connection.commit()

def clear_bookings_table():
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM bookings;"))
        connection.commit()