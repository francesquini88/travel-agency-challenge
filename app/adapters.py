import os

import httpx


class PartnerAdapters:
    def __init__(self):
        self.url = os.getenv("PARTNER_URL", "http://localhost:8001")

    def agency(self, data):
        response = httpx.post(self.url + "/agencies", json=data, timeout=30)
        response.raise_for_status()
        return response.json()["id"]

    def trip(self, data):
        response = httpx.post(self.url + "/trips", json=data, timeout=30)
        response.raise_for_status()
        return response.json()["id"]

    def reservation(self, data):
        response = httpx.post(self.url + "/reservations", json=data, timeout=30)
        response.raise_for_status()
        return response.json()["id"]

    def traveler(self, data):
        response = httpx.post(self.url + "/travelers", json=data, timeout=30)
        response.raise_for_status()
        return response.json()["id"]

    def tour(self, data):
        response = httpx.post(self.url + "/tours", json=data, timeout=30)
        response.raise_for_status()
        return response.json()["id"]

    def accommodation(self, data):
        response = httpx.post(self.url + "/accommodations", json=data, timeout=30)
        response.raise_for_status()
        return response.json()["id"]
