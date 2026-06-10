import allure
from api.order_api import OrderApi

@allure.feature("Управление заказами")
@allure.story("Получение списка заказов")
class TestListOrder:

    @allure.title("Запрос списка заказов возвращает массив")
    def test_get_order_list_returns_array(self):
        order_api = OrderApi()
        response = order_api.get_order_list()
        
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)