import pytest
import requests
from data.booking_data import DEFAULT_BOOKING
from  schemas.booking_schema import CreateBookingResponse

def test_get_mocked_success(client, mocker):
    fake_response =  mocker.Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "firstname": "MockedUser",
        "lastname": "Offline",
        "totalprice" : 999,
        "depositpaid" : True,
        "bookingdates" : {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05",
        },
    }

    mock_get = mocker.patch.object(client.session,"get",
                                   return_value = fake_response)
    response = client.get_booking(12345)

    assert response.status_code == 200
    assert response.json()["firstname"]=="MockedUser"
    mock_get.assert_called_once_with("https://restful-booker.herokuapp.com/booking/12345")


def test_get_booking_mocked_server_error(client,mocker):
    fake_response = mocker.Mock()
    fake_response.status_code = 500
    fake_response.text = "Internal Server Error"
    mocker.patch.object(client.session,"get",return_value = fake_response)
    response = client.get_booking(999)
    assert response.status_code == 500
    assert response.text =="Internal Server Error"

def test_get_booking_mocked_timeout(client,mocker):
    mocker.patch.object(client.session,"get",
                        side_effect = requests.exceptions.Timeout("Server took too long"),)

    with pytest.raises(requests.exceptions.Timeout):
        client.get_booking(999)

def test_create_booking_mock_schema(client,mocker):
    fake_response = mocker.Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "bookingid" : 777,
        "booking" : DEFAULT_BOOKING
    }

    mock_post = mocker.patch.object(client.session,"post",return_value =fake_response)
    response = client.create_booking(DEFAULT_BOOKING,schema = CreateBookingResponse)

    assert response.status_code == 200
    assert response.json()["bookingid"] == 777
    mock_post.assert_called_once_with("https://restful-booker.herokuapp.com/booking",json = DEFAULT_BOOKING)


def test_delete_booking_mock_schema(client,mocker):
    fake_response = mocker.Mock()
    fake_response.status_code = 201
    mock_delete = mocker.patch.object(
        client.session, "delete", return_value = fake_response
    )

    response = client.delete_booking(55,"fake_token_123")
    assert response.status_code == 201
    mock_delete.assert_called_once_with(
        "https://restful-booker.herokuapp.com/booking/55",
        headers={"Cookie": "token=fake_token_123"}
    )


def test_mock_bad_creds(client,mocker):
    fake_response = mocker.Mock()
    fake_response.status_code = 401
    fake_response.json.return_value = {"reason":"Bad Credentials"}
    mock_post = mocker.patch.object(client.session,
                                    "post",
                                    return_value = fake_response)

    response = client.create_token("bad", "creds")
    assert response.status_code == 401 
    assert response.json()["reason"] == "Bad Credentials"
    