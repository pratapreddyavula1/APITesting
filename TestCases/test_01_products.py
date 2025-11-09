import json
import pytest
from Base.BaseAPI import BaseAPI
from Utilities.CustomLogger import logger
from Utilities.readproperties import *

class TestProduct:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api = BaseAPI()
        logger.info("Test Started")

    def test_get_products(self):
        response = self.api.get(endpoint="/products")

        try:
            assert response.status_code == 200
            # assert response.headers["Content-Type"]==headers()
            data = response.json()
            logger.info(json.dumps(data, indent=4))

        except Exception as e:
            logger.exception(f"Test failed with an exception")  # ✅ Correct
            raise

        logger.info("Test Ended")
    def test_post_addproduct(self):
        product = {'title': 'New Product', 'price': 9.99}
        response=self.api.post("/products",data=product)
        assert response.status_code==201
        data=response.json()

        set_productid(data.get("id"))


    def test_fetch(self):
        response=self.api.get(f"/products/{get_productid()}")

        assert response.status_code == 200
        logger.info(f"Product id {get_productid()}")

    def test_checkprice(self):
        response = self.api.get(f"/products")

        data=response.json()
        logger.info(type(data))
        logger.info(f"{type(json.dumps(response.json()))}")
        logger.info(type(response.text))






