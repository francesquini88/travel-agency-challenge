from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError

from partners.db import accommodations, agencies, engine, reservations, tours, travelers, trips
from partners.scenarios import apply_scenario, router

app = FastAPI(title="Specialized Travel Services")
app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}


def save(table, payload, parent=None):
    apply_scenario(table.name)
    values = {"payload": payload}
    if parent:
        if parent not in payload:
            raise HTTPException(422, "Missing parent ID")
        values[parent] = payload[parent]
    try:
        with engine.begin() as conn:
            result = conn.execute(table.insert().values(**values))
            return {"id": result.inserted_primary_key[0]}
    except IntegrityError as exc:
        raise HTTPException(409, "Invalid parent reference") from exc


@app.post("/agencies", status_code=201)
def create_agency(payload: dict):
    return save(agencies, payload)


@app.post("/trips", status_code=201)
def create_trip(payload: dict):
    return save(trips, payload, "agency_id")


@app.post("/reservations", status_code=201)
def create_reservation(payload: dict):
    return save(reservations, payload, "trip_id")


@app.post("/travelers", status_code=201)
def create_traveler(payload: dict):
    return save(travelers, payload, "reservation_id")


@app.post("/tours", status_code=201)
def create_tour(payload: dict):
    return save(tours, payload, "reservation_id")


@app.post("/accommodations", status_code=201)
def create_accommodation(payload: dict):
    return save(accommodations, payload, "reservation_id")
