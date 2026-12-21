import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app
from app.storage import ItemStorage


class ItemsTest(unittest.TestCase):
    def setUp(self):
        isolated = patch("app.routers.items.storage", ItemStorage())
        isolated.start()
        self.addCleanup(isolated.stop)
        self.client = TestClient(app)
        self.addCleanup(self.client.close)
        created = self.client.post("/items/", json={"name": "Meter", "price": 12,
                                                    "description": "bench"})
        self.assertEqual(created.status_code, 201)
        self.item = created.json()
        self.path = f"/items/{self.item['id']}"

    def test_invalid_update_leaves_original_intact(self):
        for change in ({"price": None}, {"name": None}, {"is_active": None},
                       {"price": 0}, {"price": "Infinity"}, {"name": "  "}):
            with self.subTest(change=change):
                self.assertEqual(self.client.put(self.path, json=change).status_code, 422)
                self.assertEqual(self.client.get(self.path).json(), self.item)

    def test_partial_update_filter_delete(self):
        result = self.client.put(self.path, json={"description": None, "is_active": False})
        self.assertEqual(result.json(), {**self.item, "description": None, "is_active": False})
        self.assertEqual(self.client.get("/items/?is_active=true").json(), [])
        self.assertEqual(self.client.get("/items/?is_active=false").json(), [result.json()])
        self.assertEqual(self.client.delete(self.path).status_code, 204)
        self.assertEqual(self.client.get(self.path).status_code, 404)
