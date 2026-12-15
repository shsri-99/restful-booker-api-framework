from config.settings import API_USERNAME, API_PASSWORD

VALID_CREDENTIALS = {
    "username": API_USERNAME,
    "password": API_PASSWORD
}

DEFAULT_BOOKING = {
    "firstname": "Jim",
    "lastname": "Brown",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2018-01-01",
        "checkout": "2019-01-01"
    }
}

UPDATED_BOOKING = {
    "firstname": "Alice",
    "lastname": "Smith",
    "totalprice": 250,
    "depositpaid": False,
    "bookingdates": {
        "checkin": "2027-03-01",
        "checkout": "2027-03-10"
    }
}
PARTIAL_BOOKING={
    "firstname": "Tim",
    "lastname":"Holy"
}

INVALID_CREDENTIALS=[
    ("admin", "wrongpass"),
    ("wronguser", "password123"),
    ("", "password123"),
    ("", ""),
]