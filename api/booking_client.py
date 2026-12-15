import requests
from config.settings import BASE_URL

class BookingClient:

    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()


    def create_token(self,username,password, schema = None):
        payload = {
            "username" : username,
            "password" : password
            }
        response = self.session.post(f"{self.base_url}/auth", json=payload)
        if schema and response.status_code == 200:
            schema(**response.json())
        return response

    def authenticate(self, username,password):
        response = self.create_token(self,username,password)
        token = response.json()["token"]
        self.session.headers.update({"cookie": f"token={token}"})

    def get_booking(self,booking_id, schema = None):
        response = self.session.get(f"{self.base_url}/booking/{booking_id}")
        if schema and response.status_code == 200:
            schema(**response.json())
        return response
        

    #setup code 
    def create_booking(self,payload,schema = None):
        response = self.session.post(f"{self.base_url}/booking", json=payload)
        if schema and response.status_code == 200:
            schema(**response.json())
        return response
        
    
    #teardown code
    def delete_booking(self,booking_id,token):
        headers = {"Cookie": f"token={token}"}
        response = self.session.delete(f"{self.base_url}/booking/{booking_id}", headers=headers)
        return response 


    def update_booking(self,booking_id,payload,token,schema = None):
        headers = {"Cookie": f"token={token}"}
        response = self.session.put(f"{self.base_url}/booking/{booking_id}",
                                    json = payload,
                                    headers = headers)
        if schema and response.status_code == 200:
            schema(**response.json())
        
        return response

    def partial_booking(self,booking_id,payload, token,schema = None):
        headers = {"Cookie": f"token={token}"}
        response = self.session.patch(f"{self.base_url}/booking/{booking_id}",
                                      json=payload,
                                      headers=headers)
        if schema and response.status_code == 200:
            schema(**response.json())
      
        return response

