import json
import pytest
from Base.BaseAPI import BaseAPI
from Utilities.CustomLogger import logger
from Utilities.readproperties import *
import requests
from requests.auth import HTTPBasicAuth

class TestUser(BaseAPI):
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api=BaseAPI()

    logger.info("Test Started")
    def test_getuser(self):
        user = {'username': 'john_doe', 'email': 'john@example.com', 'password': 'pass123'}
        response=self.api.get("/users",params=user)
        assert response.status_code==200
        logger.info(response.json())
    def test_adduser(self):
        payload={'username': 'pratap', 'email': 'prata@gmail.com', 'password': 'pass123'}
        response=self.api.post("/users",json=payload)
        data=response.json()
        logger.info(data.get("id"))
        set_userid(data.get("id"))
        logger.info(f"fsfs{response.text}")
    def test_getuserid(self):
        response = self.api.get(f"/users/{get_userid()}")
        data = response.json()
        logger.info(data)


    def test_auth(self):
        login_payload = {"username": "mor_2314", "password": "83r5^_"}
        login_response = requests.post("https://fakestoreapi.com/auth/login", json=login_payload)
        token = login_response.json()["token"]
        logger.info(token)

        # Step 2: Use token in header for protected API
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get("https://fakestoreapi.com/carts/user/2", headers=headers)
        print(response.status_code)  # 200
        print(response.json())
