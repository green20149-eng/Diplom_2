import allure
import requests

from data import ResponseMessages, TestData
from helpers import get_ingredient_ids
from urls import Urls


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization(self, registered_user):
        ingredient_ids = get_ingredient_ids()

        with allure.step("Создаём заказ с авторизацией"):
            response = requests.post(
                Urls.ORDERS,
                headers={"Authorization": registered_user["access_token"]},
                json={"ingredients": [ingredient_ids[0]]},
            )
            body = response.json()

        with allure.step("Проверяем созданный заказ"):
            assert response.status_code == 200
            assert body["success"] is True
            assert isinstance(body["order"]["number"], int)

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization(self):
        ingredient_ids = get_ingredient_ids()

        with allure.step("Создаём заказ без заголовка Authorization"):
            response = requests.post(
                Urls.ORDERS,
                json={"ingredients": [ingredient_ids[0]]},
            )
            body = response.json()

        with allure.step("Проверяем фактическое поведение QA-стенда"):
            assert response.status_code == 200
            assert body["success"] is True
            assert isinstance(body["order"]["number"], int)

    @allure.title("Создание заказа с несколькими ингредиентами")
    def test_create_order_with_ingredients(self, registered_user):
        ingredient_ids = get_ingredient_ids()[:2]

        with allure.step("Создаём заказ с двумя валидными ингредиентами"):
            response = requests.post(
                Urls.ORDERS,
                headers={"Authorization": registered_user["access_token"]},
                json={"ingredients": ingredient_ids},
            )
            body = response.json()

        with allure.step("Проверяем тело успешного ответа"):
            assert response.status_code == 200
            assert body["success"] is True
            assert body["name"]
            assert isinstance(body["order"]["number"], int)

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_returns_error(self, registered_user):
        with allure.step("Создаём заказ с пустым списком ингредиентов"):
            response = requests.post(
                Urls.ORDERS,
                headers={"Authorization": registered_user["access_token"]},
                json={"ingredients": []},
            )
            body = response.json()

        with allure.step("Проверяем ошибку отсутствия ингредиентов"):
            assert response.status_code == 400
            assert body == {
                "success": False,
                "message": ResponseMessages.INGREDIENTS_REQUIRED,
            }

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash_returns_error(
        self, registered_user
    ):
        with allure.step("Создаём заказ с неверным хешем ингредиента"):
            response = requests.post(
                Urls.ORDERS,
                headers={"Authorization": registered_user["access_token"]},
                json={"ingredients": [TestData.INVALID_INGREDIENT_HASH]},
            )

            allure.attach(
                response.text,
                name="Ответ сервера",
                attachment_type=allure.attachment_type.JSON,
            )

        with allure.step("Проверяем код ответа"):
            assert response.status_code == 400

        with allure.step("Проверяем тело ответа"):
            response_body = response.json()
            assert response_body["success"] is False
            assert "message" in response_body
