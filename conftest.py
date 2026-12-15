import pytest
from api.booking_client import BookingClient
from data.booking_data import VALID_CREDENTIALS,DEFAULT_BOOKING
from db.db_helper import DBHelper
from config.settings import API_USERNAME,API_PASSWORD 

@pytest.fixture(scope = "session")
def client():
    return BookingClient()

@pytest.fixture(scope = "session")
def auth_token(client):
    response = client.create_token(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])
    return response.json()["token"]

@pytest.fixture(scope = "session")
def auth_client():
    client = BookingClient()
    client.authenticate(API_USERNAME,API_PASSWORD)
    return client

@pytest.fixture
def created_booking(client,auth_token):
    response = client.create_booking(DEFAULT_BOOKING)
    booking_id = response.json()["bookingid"]

    #setup now this will go to test and assertion
    print(f"\n[SETUP] Created booking {booking_id}")
    yield booking_id
    

    #teardown delete the booking after test
    client.delete_booking(booking_id,auth_token)
    print(f"\n[TEARDOWN] Deleted booking {booking_id}")

@pytest.fixture
def created_booking_response(client, auth_token):
    response = client.create_booking(DEFAULT_BOOKING)
    booking_id = response.json()["bookingid"]

    yield response

    client.delete_booking(booking_id, auth_token)


@pytest.fixture
def db():
    helper = DBHelper()
    helper.create_booking_table()

    yield helper
    helper.close()



