from uuid import uuid4
import requests
from data import TestData
from urls import Urls


def generate_user_data():
    unique_id = uuid4().hex
    return {
        "email": f"stellar_{unique_id}@example.com",
        "password": TestData.PASSWORD,
        "name": TestData.NAME,
    }


def generate_unique_email():
    return f"stellar_updated_{uuid4().hex}@example.com"


def register_user(user):
    return requests.post(
        Urls.REGISTER,
        json=user,
    )


def login_user(user):
    return requests.post(
        Urls.LOGIN,
        json={
            "email": user["email"],
            "password": user["password"],
        },
    )


def delete_user(access_token):
    return requests.delete(
        Urls.USER,
        headers={"Authorization": access_token},
    )


def delete_user_with_relogin(user, access_token):
    delete_response = delete_user(access_token)

    if delete_response.status_code not in (200, 202):
        login_response = login_user(user)

        if login_response.status_code == 200:
            fresh_token = login_response.json().get("accessToken")

            if fresh_token:
                delete_user(fresh_token)


def get_ingredient_ids():
    response = requests.get(Urls.INGREDIENTS)
    body = response.json()

    return [
        ingredient["_id"]
        for ingredient in body.get("data", [])
    ]
