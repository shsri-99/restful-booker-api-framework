import pytest
from data.booking_data import DEFAULT_BOOKING,UPDATED_BOOKING,PARTIAL_BOOKING, INVALID_CREDENTIALS

@pytest.mark.smoke
def test_create_auth_token(client):
    response = client.create_token("admin","password123")
    assert response.status_code == 200
    assert "token" in response.json()

@pytest.mark.smoke
def test_get_created_booking(client,created_booking):
    response = client.get_booking(created_booking)
    assert response.status_code == 200
    data = response.json()
    assert data["firstname"]== DEFAULT_BOOKING["firstname"]
    assert data["totalprice"] == DEFAULT_BOOKING["totalprice"] 

@pytest.mark.smoke
def test_update_bookings(client, created_booking,auth_token):
    response = client.update_booking(created_booking,UPDATED_BOOKING,auth_token)
    data = response.json()
    assert data["firstname"]== UPDATED_BOOKING["firstname"]
    assert data["totalprice"]== UPDATED_BOOKING["totalprice"]

@pytest.mark.smoke
def test_update_partial_booking(client,created_booking,auth_token):
    response=client.partial_booking(created_booking,PARTIAL_BOOKING,auth_token)
    data = response.json()
    assert data["firstname"]== PARTIAL_BOOKING["firstname"]
    assert data["lastname"] == PARTIAL_BOOKING["lastname"]


@pytest.mark.regression
@pytest.mark.parametrize("username,password", INVALID_CREDENTIALS)
def test_invalid_credentials(client,username,password):
    response =client.create_token(username,password)
    assert response.status_code == 200
    assert response.json()["reason"] =="Bad credentials"


@pytest.mark.smoke
def test_delete_booking(client, auth_token):

    create_resp = client.create_booking(DEFAULT_BOOKING)
    assert create_resp.status_code == 200
    booking_id = create_resp.json()["bookingid"]
    delete_resp = client.delete_booking(booking_id, auth_token)
    assert delete_resp.status_code == 201
    get_resp = client.get_booking(booking_id)
    assert get_resp.status_code == 404