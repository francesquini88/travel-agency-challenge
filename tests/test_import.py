import json
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_import():
    payload = json.loads(Path("examples/batch.json").read_text())
    with patch("app.main.PartnerAdapters") as factory:
        adapter = factory.return_value
        for index, name in enumerate(
            ["agency", "trip", "reservation", "traveler", "tour", "accommodation"], 1
        ):
            getattr(adapter, name).return_value = index
        response = client.post("/imports", json=payload)
        assert response.status_code == 201
        assert response.json()["counts"] == {
            "trips": 1, "reservations": 1, "travelers": 1, "tours": 1, "accommodations": 1
        }
        assert [call[0] for call in adapter.method_calls] == [
            "agency", "trip", "reservation", "traveler", "tour", "accommodation"
        ]


def test_invalid_batch():
    assert client.post("/imports", json={}).status_code == 422


def test_no_accommodations():
    payload = json.loads(Path("examples/batch.json").read_text())
    payload["agencia"]["viagens"][0]["reservas"][0]["hospedagens"] = []
    with patch("app.main.PartnerAdapters") as factory:
        adapter = factory.return_value
        for name in ["agency", "trip", "reservation", "traveler", "tour"]:
            getattr(adapter, name).return_value = 1
        response = client.post("/imports", json=payload)
        assert response.status_code == 201
        assert response.json()["counts"]["accommodations"] == 0
        adapter.accommodation.assert_not_called()
