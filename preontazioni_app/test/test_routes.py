from fastapi import status
from utils import clear_bookings_table, client, test_booking


def test_get_bookings_empty():
    response = client.get("/bookings")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == []


def test_get_bookings_with_existing_booking(test_booking):
    response = client.get("/bookings")
    assert response.status_code == status.HTTP_200_OK

    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == test_booking.id
    assert data[0]["customer_name"] == test_booking.customer_name


def test_create_booking():
    payload = {
        "customer_name": "Luca Bianchi",
        "service_name": "Taglio Capelli",
        "start_time": "2026-12-10T14:00:00",
        "end_time": "2026-12-10T15:00:00",
    }

    try:
        response = client.post("/bookings", json=payload)
        assert response.status_code in (status.HTTP_200_OK, status.HTTP_201_CREATED)

        data = response.json()
        assert data["customer_name"] == "Luca Bianchi"
        assert data["service_name"] == "Taglio Capelli"
        assert data["confirmed"] is True
        assert "id" in data
    finally:
        # Pulisce la tabella bookings anche se un assert fallisce
        clear_bookings_table()


def test_delete_booking(test_booking):
    response = client.delete(f"/bookings/{test_booking.id}")
    assert response.status_code in (status.HTTP_200_OK, status.HTTP_204_NO_CONTENT)

    # Verifica che dopo l'eliminazione la prenotazione non compaia più
    get_response = client.get("/bookings")
    assert get_response.status_code == status.HTTP_200_OK
    assert get_response.json() == []


def test_delete_booking_not_found():
    # Usa un ID alto che non esiste nel DB di test
    response = client.delete("/bookings/999999")
    assert response.status_code == status.HTTP_404_NOT_FOUND


# =====================================================================
# NOTE SU test_routes.py
# =====================================================================

# from utils import clear_bookings_table, client, test_booking:
# Importa il TestClient configurato sul DB di test, la fixture
# test_booking e la funzione clear_bookings_table() per ripulire i dati
# creati durante i test che non usano la fixture.

# test_get_bookings_empty():
# Controlla che quando il DB di test è vuoto, GET /bookings risponda
# 200 OK con una lista vuota [].

# test_get_bookings_with_existing_booking(test_booking):
# Passando "test_booking" come argomento, pytest esegue prima la
# fixture e crea un record sul DB di test; poi verifica che GET /bookings
# lo restituisca davvero e a fine test la fixture ripulisce tutto.

# test_create_booking():
# Invia un payload JSON con POST /bookings, verifica campi e id, e nel
# blocco finally chiama clear_bookings_table() per non lasciare "avanzi"
# nei test successivi.

# test_delete_booking(test_booking):
# Elimina la prenotazione creata dalla fixture tramite ID e ricontrolla
# con una GET successiva che la lista sia tornata vuota.

# test_delete_booking_not_found():
# Verifica che provando a eliminare un ID inesistente l'API risponda
# con 404 Not Found.