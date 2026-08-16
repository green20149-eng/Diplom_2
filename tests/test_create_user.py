import allure
import pytest
import requests

from data import ResponseMessages
from urls import Urls


@allure.feature("Создание пользователя")
class TestCreateUser:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, user_to_register):
        with allure.step("Отправляем запрос на регистрацию уникального пользователя"):
            response = requests.post(Urls.REGISTER, json=user_to_register["data"])
            body = response.json()

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 200
            assert body["success"] is True
            assert body["user"]["email"] == user_to_register["data"]["email"]
            assert body["user"]["name"] == user_to_register["data"]["name"]
            assert body["accessToken"].startswith("Bearer ")
            assert body["refreshToken"]

        user_to_register["access_token"] = body["accessToken"]

    @allure.title("Повторная регистрация уже существующего пользователя")
    def test_create_existing_user_returns_error(self, registered_user):
        with allure.step("Повторно отправляем данные зарегистрированного пользователя"):
            response = requests.post(Urls.REGISTER, json=registered_user["data"])
            body = response.json()

        with allure.step("Проверяем ошибку повторной регистрации"):
            assert response.status_code == 403
            assert body == {
                "success": False,
                "message": ResponseMessages.USER_ALREADY_EXISTS,
            }

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    @allure.title("Регистрация без одного обязательного поля")
    def test_create_user_without_required_field_returns_error(
        self, user_data, missing_field
    ):
        payload = user_data.copy()
        payload.pop(missing_field)

        with allure.step(f"Отправляем запрос без обязательного поля {missing_field}"):
            response = requests.post(Urls.REGISTER, json=payload)
            body = response.json()

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 403
            assert body == {
                "success": False,
                "message": ResponseMessages.REQUIRED_FIELDS,
            }
