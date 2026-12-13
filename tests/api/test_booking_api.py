"""API tests for https://restful-booker.herokuapp.com using Playwright's request context."""
import pytest

BASE_URL = "https://restful-booker.herokuapp.com"

BOOKING = {
    "firstname": "Ravi",
    "lastname": "Bole",
    "totalprice": 1500,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-22"},
    "additionalneeds": "Breakfast",
}


@pytest.fixture(scope="session")
def api(playwright):
    ctx = playwright.request.new_context(
        base_url=BASE_URL, extra_http_headers={"Accept": "application/json"}
    )
    yield ctx
    ctx.dispose()


@pytest.fixture(scope="session")
def token(api):
    resp = api.post("/auth", data={"username": "admin", "password": "password123"})
    assert resp.status == 200
    return resp.json()["token"]


@pytest.fixture
def booking_id(api):
    resp = api.post("/booking", data=BOOKING)
    assert resp.status == 200
    return resp.json()["bookingid"]


@pytest.mark.api
@pytest.mark.smoke
def test_create_booking(api):
    resp = api.post("/booking", data=BOOKING)
    assert resp.status == 200
    body = resp.json()
    assert body["booking"]["firstname"] == "Ravi"
    assert body["booking"]["totalprice"] == 1500


@pytest.mark.api
def test_get_booking(api, booking_id):
    resp = api.get(f"/booking/{booking_id}")
    assert resp.status == 200
    assert resp.json()["lastname"] == "Bole"


@pytest.mark.api
def test_update_booking_with_token(api, booking_id, token):
    updated = {**BOOKING, "firstname": "Teja", "totalprice": 2000}
    resp = api.put(f"/booking/{booking_id}", data=updated, headers={"Cookie": f"token={token}"})
    assert resp.status == 200
    assert resp.json()["firstname"] == "Teja"


@pytest.mark.api
def test_update_booking_without_token_is_forbidden(api, booking_id):
    resp = api.put(f"/booking/{booking_id}", data=BOOKING)
    assert resp.status == 403


@pytest.mark.api
def test_delete_booking_then_get_returns_404(api, booking_id, token):
    resp = api.delete(f"/booking/{booking_id}", headers={"Cookie": f"token={token}"})
    assert resp.status == 201
    assert api.get(f"/booking/{booking_id}").status == 404


@pytest.mark.api
def test_get_nonexistent_booking_returns_404(api):
    assert api.get("/booking/99999999").status == 404


@pytest.mark.api
def test_login_with_wrong_credentials_gives_no_token(api):
    resp = api.post("/auth", data={"username": "admin", "password": "wrong"})
    assert "token" not in resp.json()
