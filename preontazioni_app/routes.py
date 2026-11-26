from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import BookingDB
from schemas import BookingCreate, BookingResponse

router = APIRouter(prefix="/bookings", tags=["Bookings"])


# 5. LE 4 ROTTE CRUD

# READ: Legge tutte le prenotazioni
@router.get("", response_model=list[BookingResponse])
def get_bookings(db: Session = Depends(get_db)):
    return db.query(BookingDB).all()


# CREATE: Crea una nuova prenotazione evitando sovrapposizioni
@router.post("", response_model=BookingResponse)
def create_booking(booking: BookingCreate, db: Session = Depends(get_db)):
    # Controlla se esiste già una prenotazione attiva sullo stesso servizio in quell'orario
    conflitto = db.query(BookingDB).filter(
        BookingDB.service_name == booking.service_name,
        BookingDB.confirmed == True,
        BookingDB.start_time < booking.end_time,
        BookingDB.end_time > booking.start_time
    ).first()

    if conflitto:
        raise HTTPException(status_code=400, detail="Orario già occupato per questo servizio!")

    # Se è libero, crea e salva nel database
    nuova_prenotazione = BookingDB(**booking.model_dump())
    db.add(nuova_prenotazione)
    db.commit()
    db.refresh(nuova_prenotazione)
    return nuova_prenotazione


# UPDATE: Cambia stato (Confermata <-> Annullata)
@router.put("/{booking_id}", response_model=BookingResponse)
def toggle_booking(booking_id: int, db: Session = Depends(get_db)):
    prenotazione = db.query(BookingDB).filter(BookingDB.id == booking_id).first()
    if not prenotazione:
        raise HTTPException(status_code=404, detail="Prenotazione non trovata")

    prenotazione.confirmed = not prenotazione.confirmed
    db.commit()
    db.refresh(prenotazione)
    return prenotazione


# DELETE: Elimina definitivamente dal database
@router.delete("/{booking_id}")
def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    prenotazione = db.query(BookingDB).filter(BookingDB.id == booking_id).first()
    if not prenotazione:
        raise HTTPException(status_code=404, detail="Prenotazione non trovata")

    db.delete(prenotazione)
    db.commit()
    return {"message": "Prenotazione eliminata"}


# =====================================================================
# NOTE SU routes.py
# =====================================================================

# APIRouter(prefix="/bookings", tags=["Bookings"]):
# Crea un router modulare con prefisso /bookings (così le rotte interne
# usano solo "" e "/{booking_id}") e raggruppa le rotte sotto Bookings
# in Swagger (/docs).

# GET /bookings:
# Restituisce la lista completa di tutte le prenotazioni salvate sul
# database.

# POST /bookings:
# Controlla prima nel database se esiste già una prenotazione attiva
# (confirmed == True) per lo stesso service_name con orario
# sovrapposto (start_time < booking.end_time e end_time > booking.start_time).
# Se c'è conflitto restituisce 400; altrimenti crea il record con
# BookingDB(**booking.model_dump()), lo salva e lo restituisce.

# PUT /bookings/{booking_id}:
# Cerca la prenotazione per id (restituisce 404 se non esiste) e inverte
# confirmed (True <-> False). Quando diventa False, quello slot orario
# torna prenotabile da altri.

# DELETE /bookings/{booking_id}:
# Cerca la prenotazione per id (restituisce 404 se non esiste) e la
# elimina definitivamente dal database.