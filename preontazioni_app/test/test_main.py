from fastapi import status
from main import app
from utils import client


def test_app_title():
    assert app.title == "Booking App"


def test_bookings_routes_registered():
    paths = [route.path for route in app.routes]
    assert "/bookings" in paths
    assert "/bookings/{booking_id}" in paths


def test_get_bookings_endpoint_reachable():
    response = client.get("/bookings")
    assert response.status_code != status.HTTP_404_NOT_FOUND


# =====================================================================
# NOTE SU test_main.py
# =====================================================================

# client (da utils.py):
# È il TestClient già configurato con l'override del database di test,
# così non dobbiamo ricrearlo in ogni file di test.

# test_app_title():
# Controlla che l'istanza FastAPI in main.py abbia il titolo atteso.

# test_bookings_routes_registered():
# Scorre le rotte registrate su app e verifica che i percorsi principali
# delle prenotazioni esistano davvero.

# test_get_bookings_endpoint_reachable():
# Fa una chiamata GET a /bookings e verifica che non restituisca 404
# (quindi il router è collegato e l'indirizzo esiste).