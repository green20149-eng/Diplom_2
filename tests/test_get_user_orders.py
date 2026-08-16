import allure
import requests

from data import ResponseMessages
from urls import Urls


@allure.feature("Получение заказов конкретного пользователя")
class TestGetUserOrders:
    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_orders_authorized_user(self, registered_user, ingredient_ids):
        with allure.step("Создаём заказ пользователя для предусловия"):
            create_response = requests.post(
                Urls.ORDERS,
                headers={"Authorization": registered_user["access_token"]},
                json={"ingredients": [ingredient_ids[0]]},
            )
            create_body = create_response.json()
            assert create_response.status_code == 200
            created_order_number = create_body["order"]["number"]

        with allure.step("Получаем список заказов авторизованного пользователя"):
            response = requests.get(
                Urls.ORDERS,
                headers={"Authorization": registered_user["access_token"]},
            )
            body = response.json()

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 200
            assert body["success"] is True
            assert isinstance(body["orders"], list)
            assert any(
                order["number"] == created_order_number for order in body["orders"]
            )
            assert isinstance(body["total"], int)
            assert isinstance(body["totalToday"], int)

    @allure.title("Получение заказов без авторизации")
    def test_get_orders_unauthorized_user_returns_error(self):
        with allure.step("Запрашиваем заказы без заголовка Authorization"):
            response = requests.get(Urls.ORDERS)
            body = response.json()

        with allure.step("Проверяем ошибку отсутствия авторизации"):
            assert response.status_code == 401
            assert body == {
                "success": False,
                "message": ResponseMessages.AUTH_REQUIRED,
            }
