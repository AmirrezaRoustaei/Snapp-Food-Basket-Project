
import unittest
from fastapi.testclient import TestClient
from app import app, items


class BasketAPITests(unittest.TestCase):

    def setUp(self):
        items.clear()
        self.client = TestClient(app)

        # Reset the coupon between tests.
        import app as basket_app
        basket_app.active_coupon = None

    def test_get_empty_basket(self):
        response = self.client.get("/basket")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["total"], 0)

    def test_add_item_successfully(self):
        response = self.client.post(
            "/basket/items",
            json={
                "item_id": "pizza-1",
                "name": "Pizza",
                "price": 200000,
                "quantity": 2,
            },
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["total"], 400000)

    def test_reject_zero_price(self):
        response = self.client.post(
            "/basket/items",
            json={
                "item_id": "pizza-1",
                "name": "Pizza",
                "price": 0,
                "quantity": 1,
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(len(items), 0)

    def test_reject_quantity_above_limit(self):
        response = self.client.post(
            "/basket/items",
            json={
                "item_id": "pizza-1",
                "name": "Pizza",
                "price": 200000,
                "quantity": 6,
            },
        )

        self.assertEqual(response.status_code, 400)

    def test_update_quantity(self):
        self.client.post(
            "/basket/items",
            json={
                "item_id": "pizza-1",
                "name": "Pizza",
                "price": 200000,
                "quantity": 1,
            },
        )

        response = self.client.patch(
            "/basket/items/pizza-1",
            json={"quantity": 3},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["total"], 600000)

    def test_delete_item(self):
        self.client.post(
            "/basket/items",
            json={
                "item_id": "pizza-1",
                "name": "Pizza",
                "price": 200000,
                "quantity": 1,
            },
        )

        response = self.client.delete("/basket/items/pizza-1")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["total"], 0)

    def test_delete_missing_item(self):
        response = self.client.delete("/basket/items/unknown")

        self.assertEqual(response.status_code, 404)

    def test_apply_coupon(self):
        self.client.post(
            "/basket/items",
            json={
                "item_id": "pizza-1",
                "name": "Pizza",
                "price": 200000,
                "quantity": 1,
            },
        )

        response = self.client.post(
            "/basket/coupon",
            json={"code": "SAVE10"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["discount"], 20000)
        self.assertEqual(response.json()["final_total"], 180000)

    def test_reject_invalid_coupon(self):
        response = self.client.post(
            "/basket/coupon",
            json={"code": "INVALID"},
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main(verbosity=2)
