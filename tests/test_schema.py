import pytest
from pydantic import ValidationError
from data.booking_data import VALID_CREDENTIALS, DEFAULT_BOOKING
from schemas.booking_schema import (
    BookingResponse,
    CreateBookingResponse,
    TokenResponse,
)


def test_auth_token_contract(client):
    response = client.create_token(
        VALID_CREDENTIALS["username"],
        VALID_CREDENTIALS["password"],
        schema=TokenResponse,
    )
    assert response.status_code == 200


def test_create_booking_contract(created_booking_response):
    assert created_booking_response.status_code == 200
    CreateBookingResponse(**created_booking_response.json())


def test_schema_rejects_negative_price():
    bad_api_data = {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": -50,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-02",
        },
    }

    with pytest.raises(ValidationError):
        BookingResponse(**bad_api_data)