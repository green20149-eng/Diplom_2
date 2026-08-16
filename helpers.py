from uuid import uuid4
from data import TestData


def generate_user_data():
    unique_id = uuid4().hex
    return {
        "email": f"stellar_{unique_id}@example.com",
        "password": TestData.PASSWORD,
        "name": TestData.NAME,
    }


def generate_unique_email():
    return f"stellar_updated_{uuid4().hex}@example.com"
