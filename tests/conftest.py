import os
import sys
import pytest
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.account_service import AccountService
from services.bookstore_service import BookStoreService
from config import USERNAME, PASSWORD

@pytest.fixture(scope="module")
def account_service():
    return AccountService()

@pytest.fixture(scope="module")
def bookstore_service():
    return BookStoreService()

@pytest.fixture(scope="module")
def user_credentials():
    return {
        "username": USERNAME,
        "password": PASSWORD
    }

@pytest.fixture(scope="module")
def auth_token(account_service, user_credentials):
    response = account_service.generate_token(
        user_credentials["username"],
        user_credentials["password"]
    )
    assert response.status_code == 200
    token_data = response.json()
    assert token_data["status"] == "Success"
    assert "token" in token_data
    return token_data["token"]
