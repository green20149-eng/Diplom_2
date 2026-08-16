import allure
import requests

from data import ResponseMessages
from urls import Urls


@allure.feature("Логин пользователя")
class TestLoginUser:
    @allure.title("Логин существующего пользователя")
    def test_login_existing_user(self, registered_user):
        credentials = {
            "email": registered_user["data"]["email"],
            "password": registered_user["data"]["password"],
        }

        with allure.step("Авторизуем существующего пользователя"):
            response = requests.post(Urls.LOGIN, json=credentials)
            body = response.json()

        with allure.step("Проверяем успешную авторизацию"):
            assert response.status_code == 200
            assert body["success"] is True
            assert body["user"]["email"] == registered_user["data"]["email"]
            assert body["user"]["name"] == registered_user["data"]["name"]
            assert body["accessToken"].startswith("Bearer ")
            assert body["refreshToken"]

    @allure.title("Логин с неверным логином и паролем")
    def test_login_with_invalid_credentials_returns_error(self, registered_user):
        invalid_credentials = {
            "email": "wrong_user@example.com",
            "password": "wrong_password",
        }

        with allure.step("Авторизуемся с неверными логином и паролем"):
            response = requests.post(Urls.LOGIN, json=invalid_credentials)
            body = response.json()

        with allure.step("Проверяем ошибку авторизации"):
            assert response.status_code == 401
            assert body == {
                "success": False,
                "message": ResponseMessages.INVALID_CREDENTIALS,
            }
