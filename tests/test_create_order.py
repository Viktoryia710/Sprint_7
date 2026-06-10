import pytest
import allure
from api.order_api import OrderApi

@allure.feature("Управление заказами")
@allure.story("Создание заказа")
class TestCreateOrder:

    @allure.title("Выбор цвета при создании заказа: {colors_param}")
    @pytest.mark.parametrize("colors_param", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_different_colors(self, colors_param):
        order_api = OrderApi()
        
        order_payload = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2026-06-15",
            "comment": "Saske, come back!",
            "color": colors_param
        }
        
        response = order_api.create_order(order_payload)
        
        assert response.status_code == 201
        assert "track" in response.json()