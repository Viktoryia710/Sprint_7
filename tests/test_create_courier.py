import pytest
import allure
from api.courier_api import CourierApi
from data import TestData

@allure.feature("Управление курьерами")
@allure.story("Создание курьера")
class TestCreateCourier:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.courier_api = CourierApi()
        self.created_couriers_ids = []
        yield
        for courier_id in self.created_couriers_ids:
            self.courier_api.delete_courier(courier_id)

    @allure.title("Успешное создание курьера")
    def test_success_courier_creation(self):
        payload = TestData.create_courier_payload()
        response = self.courier_api.create_courier(payload)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        login_response = self.courier_api.login_courier({"login": payload["login"], "password": payload["password"]})
        if login_response.status_code == 200:
            self.created_couriers_ids.append(login_response.json()["id"])

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_cannot_create_duplicate_courier(self):
        payload = TestData.create_courier_payload()
        
        res1 = self.courier_api.create_courier(payload)
        assert res1.status_code == 201
        
        res2 = self.courier_api.create_courier(payload)
        assert res2.status_code == 409  
        assert "Этот логин уже используется" in res2.json()["message"]

    @allure.title("Ошибка создания при отсутствии обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field(self, missing_field):
        payload = TestData.create_courier_payload()
        del payload[missing_field]
        
        response = self.courier_api.create_courier(payload)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"