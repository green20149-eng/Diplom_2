import allure
import pytest
import requests

from helpers import generate_user_data
from urls import Urls


@pytest.fixture
def user_to_register():
    context = {
        "data": generate_user_data(),
        "access_token": None,
    }

    yield context

    if context["access_token"]:
        with allure.step("Удаляем созданного в тесте пользователя"):
            requests.delete(
                Urls.USER,
                headers={"Authorization": context["access_token"]},
            )


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def registered_user():
    user = generate_user_data()

    with allure.step("Создаём пользователя для предусловия"):
        response = requests.post(Urls.REGISTER, json=user)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True

    context = {
        "data": user,
        "access_token": body["accessToken"],
        "refresh_token": body["refreshToken"],
    }

    yield context

    with allure.step("Удаляем пользователя после теста"):
        delete_response = requests.delete(
            Urls.USER,
            headers={"Authorization": context["access_token"]},
        )

        if delete_response.status_code not in (200, 202):
            login_response = requests.post(
                Urls.LOGIN,
                json={
                    "email": context["data"]["email"],
                    "password": context["data"]["password"],
                },
            )
            if login_response.status_code == 200:
                fresh_token = login_response.json()["accessToken"]
                requests.delete(
                    Urls.USER,
                    headers={"Authorization": fresh_token},
                )


@pytest.fixture
def ingredient_ids():
    with allure.step("Получаем валидные хеши ингредиентов для предусловия"):
        response = requests.get(Urls.INGREDIENTS)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert len(body["data"]) >= 2

    return [body["data"][0]["_id"], body["data"][1]["_id"]]
