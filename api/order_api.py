import requests
from config import Config

class OrderApi:
    def __init__(self):
        self.base_url = Config.BASE_URL

    def create_order(self, payload):
        return requests.post(f"{self.base_url}{Config.ORDERS}", json=payload)

    def get_order_list(self, params=None):
        return requests.get(f"{self.base_url}{Config.ORDERS}", params=params)