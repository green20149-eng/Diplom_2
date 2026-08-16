import allure
import pytest
import requests

from data import ResponseMessages, TestData
from helpers import generate_unique_email
from urls import Urls


@allure.feature("Изменение данных пользователя")
class TestUpdateUser:
    @allure.title("Изменение email авторизованного пользователя")
    def test_update_email_with_authorization(self, registered_user):
        new_email = generate_unique_email()

        with allure.step("Изменяем email с токеном авторизации"):
            response = requests.patch(
                Urls.USER,
                headers={"Authorization": registered_user["access_token"]},
                json={"email": new_email},
            )
            body = response.json()

        with allure.step("Проверяем обновлённый email"):
            assert response.status_code == 200
            assert body["success"] is True
            assert body["user"]["email"] == new_email

        registered_user["data"]["email"] = new_email

    @allure.title("Изменение имени авторизованного пользователя")
    def test_update_name_with_authorization(self, registered_user):
        with allure.step("Изменяем имя с токеном авторизации"):
            response = requests.patch(
                Urls.USER,
                headers={"Authorization": registered_user["access_token"]},
                json={"name": TestData.UPDATED_NAME},
            )
            body = response.json()

        with allure.step("Проверяем обновлённое имя"):
            assert response.status_code == 200
            assert body["success"] is True
            assert body["user"]["name"] == TestData.UPDATED_NAME

    @allure.title("Изменение пароля авторизованного пользователя")
    def test_update_password_with_authorization(self, registered_user):
        with allure.step("Изменяем пароль с токеном авторизации"):
            update_response = requests.patch(
                Urls.USER,
                headers={"Authorization": registered_user["access_token"]},
                json={"password": TestData.UPDATED_PASSWORD},
            )
            update_body = update_response.json()

        with allure.step("Проверяем успешный ответ на изменение пароля"):
            assert update_response.status_code == 200
            assert update_body["success"] is True
            assert update_body["user"]["email"] == registered_user["data"]["email"]

        with allure.step("Проверяем вход с новым паролем"):
            login_response = requests.post(
                Urls.LOGIN,
                json={
                    "email": registered_user["data"]["email"],
                    "password": TestData.UPDATED_PASSWORD,
                },
            )
            login_body = login_response.json()
            assert login_response.status_code == 200
            assert login_body["success"] is True

        registered_user["data"]["password"] = TestData.UPDATED_PASSWORD

    @pytest.mark.parametrize(
        "field,new_value",
        [
            ("email", "unauthorized_updated@example.com"),
            ("password", TestData.UPDATED_PASSWORD),
            ("name", TestData.UPDATED_NAME),
        ],
    )
    @allure.title("Изменение любого поля без авторизации возвращает ошибку")
    def test_update_user_without_authorization_returns_error(
        self, registered_user, field, new_value
    ):
        with allure.step(f"Пытаемся изменить поле {field} без токена"):
            response = requests.patch(Urls.USER, json={field: new_value})
            body = response.json()

        with allure.step("Проверяем ошибку отсутствия авторизации"):
            assert response.status_code == 401
            assert body == {
                "success": False,
                "message": ResponseMessages.AUTH_REQUIRED,
            }
