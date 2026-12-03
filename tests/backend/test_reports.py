"""
Tests for report endpoints (/api/reports/quarterly, /api/reports/monthly-trends).
"""
import pytest

QUARTERLY = "/api/reports/quarterly"
TRENDS = "/api/reports/monthly-trends"


def orders_for(client, **params):
    return client.get("/api/orders", params=params).json()


class TestReportsEndpoints:
    """Test suite for report filtering."""

    def test_quarterly_unfiltered_returns_all_quarters(self, client):
        data = client.get(QUARTERLY).json()
        assert [q["quarter"] for q in data] == ["Q1-2025", "Q2-2025", "Q3-2025", "Q4-2025"]
        assert sum(q["total_orders"] for q in data) == len(orders_for(client))

    def test_trends_unfiltered_returns_all_months(self, client):
        data = client.get(TRENDS).json()
        assert len(data) > 0
        assert [m["month"] for m in data] == sorted(m["month"] for m in data)
        assert sum(m["order_count"] for m in data) == len(orders_for(client))

    def test_quarterly_warehouse_filter_matches_manual_aggregation(self, client):
        full = client.get(QUARTERLY).json()
        data = client.get(QUARTERLY, params={"warehouse": "Tokyo"}).json()
        orders = orders_for(client, warehouse="Tokyo")
        assert 0 < sum(q["total_orders"] for q in data) < sum(q["total_orders"] for q in full)
        assert sum(q["total_orders"] for q in data) == len(orders)
        assert abs(sum(q["total_revenue"] for q in data)
                   - sum(o["total_value"] for o in orders)) < 0.01
        assert sum(q["delivered_orders"] for q in data) == sum(
            1 for o in orders if o["status"] == "Delivered")

    def test_trends_warehouse_filter_matches_manual_aggregation(self, client):
        data = client.get(TRENDS, params={"warehouse": "London"}).json()
        orders = orders_for(client, warehouse="London")
        assert sum(m["order_count"] for m in data) == len(orders)
        for m in data:
            in_month = [o for o in orders if o["order_date"][:7] == m["month"]]
            assert m["order_count"] == len(in_month)
            assert abs(m["revenue"] - sum(o["total_value"] for o in in_month)) < 0.01

    def test_quarterly_month_quarter_filter(self, client):
        data = client.get(QUARTERLY, params={"month": "Q2-2025"}).json()
        assert [q["quarter"] for q in data] == ["Q2-2025"]

    def test_trends_month_quarter_filter(self, client):
        data = client.get(TRENDS, params={"month": "Q2-2025"}).json()
        assert data
        assert {m["month"] for m in data} <= {"2025-04", "2025-05", "2025-06"}

    def test_single_month_filter(self, client):
        trends = client.get(TRENDS, params={"month": "2025-05"}).json()
        assert [m["month"] for m in trends] == ["2025-05"]
        quarterly = client.get(QUARTERLY, params={"month": "2025-05"}).json()
        assert [q["quarter"] for q in quarterly] == ["Q2-2025"]
        assert quarterly[0]["total_orders"] == trends[0]["order_count"]

    def test_status_filter(self, client):
        data = client.get(QUARTERLY, params={"status": "delivered"}).json()
        assert data
        for q in data:
            assert q["delivered_orders"] == q["total_orders"]
            assert q["fulfillment_rate"] == 100.0
        trends = client.get(TRENDS, params={"status": "Delivered"}).json()
        for m in trends:
            assert m["delivered_count"] == m["order_count"]

    def test_category_filter(self, client):
        orders = orders_for(client, category="Sensors")
        assert orders
        data = client.get(QUARTERLY, params={"category": "sensors"}).json()
        assert sum(q["total_orders"] for q in data) == len(orders)
        trends = client.get(TRENDS, params={"category": "Sensors"}).json()
        assert sum(m["order_count"] for m in trends) == len(orders)

    @pytest.mark.parametrize("url", [QUARTERLY, TRENDS])
    def test_all_values_behave_as_no_filter(self, client, url):
        baseline = client.get(url).json()
        params = {"warehouse": "all", "category": "all", "status": "all", "month": "all"}
        assert client.get(url, params=params).json() == baseline

    @pytest.mark.parametrize("url", [QUARTERLY, TRENDS])
    def test_unmatched_filter_returns_empty_list(self, client, url):
        for params in ({"warehouse": "Nowhere"}, {"status": "nonexistent"},
                       {"month": "2030-01"}):
            response = client.get(url, params=params)
            assert response.status_code == 200
            assert response.json() == []
