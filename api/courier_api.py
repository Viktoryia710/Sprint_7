import requests
from config import Config

class CourierApi:
    def __init__(self):
        self.base_url = Config.BASE_URL

    def create_courier(self, payload):
        return requests.post(f"{self.base_url}{Config.COURIER_CREATE}", data=payload)

    def login_courier(self, payload):
        return requests.post(f"{self.base_url}{Config.COURIER_LOGIN}", data=payload)

    def delete_courier(self, courier_id):
        return requests.delete(f"{self.base_url}{Config.COURIER_DELETE}{courier_id}")