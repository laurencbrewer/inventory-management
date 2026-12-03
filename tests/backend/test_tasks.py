"""
Tests for task and purchase order API endpoints.
"""
import pytest


@pytest.fixture(autouse=True)
def clean_state():
    """Tasks/POs live in module-level lists; restore them after each test."""
    from mock_data import tasks, purchase_orders
    t, p = list(tasks), list(purchase_orders)
    yield
    tasks[:] = t
    purchase_orders[:] = p


class TestTaskEndpoints:
    """Test suite for task endpoints."""

    def test_get_tasks(self, client):
        response = client.get("/api/tasks")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_create_task(self, client):
        payload = {"title": "Check stock", "priority": "high", "dueDate": "2025-10-20"}
        response = client.post("/api/tasks", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Check stock"
        assert data["priority"] == "high"
        assert data["dueDate"] == "2025-10-20"
        assert data["status"] == "pending"
        assert isinstance(data["id"], str)
        assert any(t["id"] == data["id"] for t in client.get("/api/tasks").json())

    def test_create_task_validation(self, client):
        response = client.post("/api/tasks", json={"priority": "low"})
        assert response.status_code == 422

    def test_toggle_task(self, client):
        task = client.post("/api/tasks", json={"title": "T", "priority": "low", "dueDate": "2025-10-20"}).json()
        r = client.patch(f"/api/tasks/{task['id']}")
        assert r.status_code == 200
        assert r.json()["status"] == "completed"
        r = client.patch(f"/api/tasks/{task['id']}")
        assert r.json()["status"] == "pending"

    def test_toggle_task_not_found(self, client):
        assert client.patch("/api/tasks/nope").status_code == 404

    def test_delete_task(self, client):
        task = client.post("/api/tasks", json={"title": "T", "priority": "low", "dueDate": "2025-10-20"}).json()
        assert client.delete(f"/api/tasks/{task['id']}").status_code == 200
        assert all(t["id"] != task["id"] for t in client.get("/api/tasks").json())

    def test_delete_task_not_found(self, client):
        assert client.delete("/api/tasks/nope").status_code == 404

    def test_task_ids_not_reused_after_delete(self, client):
        body = {"title": "T", "priority": "low", "dueDate": "2025-10-20"}
        a = client.post("/api/tasks", json=body).json()
        b = client.post("/api/tasks", json=body).json()
        client.delete(f"/api/tasks/{a['id']}")
        c = client.post("/api/tasks", json=body).json()
        assert c["id"] not in (a["id"], b["id"])


class TestPurchaseOrderEndpoints:
    """Test suite for purchase order endpoints."""

    def _payload(self, backlog_id):
        return {
            "backlog_item_id": backlog_id,
            "supplier_name": "Acme",
            "quantity": 10,
            "unit_cost": 5.5,
            "expected_delivery_date": "2025-11-01",
        }

    def test_create_and_get_purchase_order(self, client):
        backlog_id = client.get("/api/backlog").json()[0]["id"]
        r = client.post("/api/purchase-orders", json=self._payload(backlog_id))
        assert r.status_code == 201
        assert r.json()["backlog_item_id"] == backlog_id
        g = client.get(f"/api/purchase-orders/{backlog_id}")
        assert g.status_code == 200
        assert g.json()["supplier_name"] == "Acme"
        # backlog now reports the PO
        assert client.get("/api/backlog").json()[0]["has_purchase_order"] is True

    def test_create_duplicate_purchase_order(self, client):
        backlog_id = client.get("/api/backlog").json()[0]["id"]
        client.post("/api/purchase-orders", json=self._payload(backlog_id))
        assert client.post("/api/purchase-orders", json=self._payload(backlog_id)).status_code == 400

    def test_create_purchase_order_unknown_backlog(self, client):
        assert client.post("/api/purchase-orders", json=self._payload("nope")).status_code == 404

    def test_get_purchase_order_not_found(self, client):
        assert client.get("/api/purchase-orders/nope").status_code == 404
