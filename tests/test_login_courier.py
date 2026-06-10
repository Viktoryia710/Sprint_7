import pytest
import allure
from api.courier_api import CourierApi
from data import TestData

@allure.feature("Управление курьерами")
@allure.story("Авторизация курьера")
class TestLoginCourier:

    @pytest.fixture(autouse=True)
    def create_active_courier(self):
        self.courier_api = CourierApi()
        self.payload = TestData.create_courier_payload()
        
        self.courier_api.create_courier(self.payload)
        yield
        
        login_res = self.courier_api.login_courier({
            "login": self.payload["login"], 
            "password": self.payload["password"]
        })
        if login_res.status_code == 200:
            self.courier_api.delete_courier(login_res.json()["id"])

    @allure.title("Успешная авторизация курьера возвращает id")
    def test_success_login(self):
        login_data = {
            "login": self.payload["login"], 
            "password": self.payload["password"]
        }
        response = self.courier_api.login_courier(login_data)
        
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Ошибка авторизации с неверной парой логин-пароль")
    def test_login_with_wrong_password(self):
        login_data = {
            "login": self.payload["login"], 
            "password": "wrong_password_123"
        }
        response = self.courier_api.login_courier(login_data)
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"