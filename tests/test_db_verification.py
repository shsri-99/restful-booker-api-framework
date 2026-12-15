from data.booking_data import DEFAULT_BOOKING

def test_create_booking_persist_in_db(client,auth_token,db):
    response = client.create_booking(DEFAULT_BOOKING)
    assert response.status_code == 200

    api_data = response.json()
    booking_id  = api_data["bookingid"]
    db.insert_booking(booking_id,api_data["booking"])
    db_row = db.get_booking_by_id(booking_id)

    assert db_row is not None
    assert db_row["booking_id"] == booking_id
    assert db_row["firstname"] == DEFAULT_BOOKING["firstname"]
    assert db_row["lastname"] == DEFAULT_BOOKING["lastname"]
    assert db_row["totalprice"] == DEFAULT_BOOKING["totalprice"]

    client.delete_booking(booking_id,auth_token)


def test_patial_update_booking_db(client,auth_token,db):
    create_resp  = client.create_booking(DEFAULT_BOOKING)
    booking_id = create_resp.json()["bookingid"]
    db.insert_booking(booking_id,create_resp.json()["booking"])

    patch_payload ={"firstname": "Alice"}
    patch_resp = client.partial_booking(booking_id,patch_payload,auth_token)
    assert patch_resp.status_code == 200

    db.update_booking_firstname(booking_id,patch_resp.json()["firstname"])
    db_row = db.get_booking_by_id(booking_id)

    assert db_row["firstname"] == "Alice"
    assert db_row["lastname"] == DEFAULT_BOOKING["lastname"]


def test_delete_booking_removes_row_from_db(client,auth_token,db):
    create_resp = client.create_booking(DEFAULT_BOOKING)
    booking_id = create_resp.json()["bookingid"]
    db.insert_booking(booking_id, create_resp.json()["booking"])


    delete_resp = client.delete_booking(booking_id,auth_token)
    assert delete_resp.status_code ==201
    db.delete_booking(booking_id)

    db_row= db.get_booking_by_id(booking_id)
    assert db_row is None