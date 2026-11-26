from datetime import datetime
from pydantic import BaseModel, model_validator, ConfigDict


# 3. SCHEMI PYDANTIC (Controllo dei dati in ingresso e in uscita)
class BookingCreate(BaseModel):
    customer_name: str
    service_name: str
    start_time: datetime
    end_time: datetime

    # Controllo automatico: l'ora di fine non può essere prima dell'inizio
    @model_validator(mode='after')
    def check_dates(self):
        if self.end_time <= self.start_time:
            raise ValueError("L'orario di fine deve essere successivo all'inizio")
        return self

#Definisce come FastAPI restituirà i dati all'utente in formato JSON. from_attributes = True permette 
# a Pydantic di leggere direttamente gli oggetti estratti dal database SQLAlchemy.
class BookingResponse(BaseModel):
    id: int
    customer_name: str
    service_name: str
    start_time: datetime
    end_time: datetime
    confirmed: bool

    model_config = ConfigDict(from_attributes=True)


# =====================================================================
# NOTE SU schemas.py
# =====================================================================

# BookingCreate:
# Definisce i dati che il client (o Swagger) deve inviare per creare
# una prenotazione. Non include id o confirmed perché vengono gestiti
# dal backend.

# @model_validator(mode="after"):
# Controllo automatico che scatta dopo la validazione dei campi.
# Verifica che end_time sia maggiore di start_time: se qualcuno prova
# a prenotare dalle 16:00 alle 15:00, FastAPI blocca la richiesta con
# errore 422.

# BookingResponse:
# Definisce come FastAPI restituirà i dati all'utente in formato JSON.

# model_config = ConfigDict(from_attributes=True):
# Permette a Pydantic di leggere direttamente gli attributi degli oggetti
# estratti dal database SQLAlchemy (equivalente moderno di
# class Config: from_attributes = True).