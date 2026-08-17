import allure
import pytest

from helpers import (
    delete_user,
    delete_user_with_relogin,
    generate_user_data,
    register_user,
)


@pytest.fixture
def user_to_register():
    context = {
        "data": generate_user_data(),
        "access_token": None,
    }

    yield context

    if context["access_token"]:
        with allure.step("Удаляем созданного в тесте пользователя"):
            delete_user(context["access_token"])


@pytest.fixture
def registered_user():
    user = generate_user_data()

    with allure.step("Создаём пользователя для предусловия"):
        response = register_user(user)
        body = response.json()

    context = {
        "data": user,
        "access_token": body["accessToken"],
        "refresh_token": body["refreshToken"],
    }

    yield context

    with allure.step("Удаляем пользователя после теста"):
        delete_user_with_relogin(
            context["data"],
            context["access_token"],
        )