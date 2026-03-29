"""
Tests for application health check endpoint.
These verify the base API setup is working correctly.
"""

class TestHealthCheck:
    def test_health_check_returns_200(self, client):
        response = client.get("/")
        assert response.status_code == 200

    def test_health_check_returns_standard_response_envelope(self, client):
        response = client.get("/")
        data = response.json()
        assert data["status"] == "success"
        assert data["data"]["message"] == "Salary Management API is running"
        assert data["error"] is None

def test_get_db_yields_and_closes():
    from app.database import get_db, SessionLocal
    gen = get_db()
    db = next(gen)
    assert db is not None
    assert isinstance(db, SessionLocal().__class__)
    try:
        next(gen)
    except StopIteration:
        pass  # Generator should close cleanly
