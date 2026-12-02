import httpx
from fastapi import FastAPI, HTTPException

from app.adapters import PartnerAdapters
from app.models import Batch

app = FastAPI(title="Travel Agency Imports")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/imports", status_code=201)
def import_batch(batch: Batch):
    adapters = PartnerAdapters()
    counts = {"trips": 0, "reservations": 0, "travelers": 0, "tours": 0, "accommodations": 0}
    try:
        agency_id = adapters.agency({"identificacao": batch.agencia.identificacao})
        for trip in batch.agencia.viagens:
            trip_id = adapters.trip({"agency_id": agency_id, "nomeViagem": trip.nomeViagem})
            counts["trips"] += 1
            for reservation in trip.reservas:
                data = reservation.model_dump(
                    mode="json", exclude={"viajantes", "passeiosProgramados", "hospedagens"}
                )
                data["trip_id"] = trip_id
                reservation_id = adapters.reservation(data)
                counts["reservations"] += 1
                traveler_ids = {}
                for traveler in reservation.viajantes:
                    data = traveler.model_dump(mode="json")
                    data["reservation_id"] = reservation_id
                    traveler_ids[traveler.documento] = adapters.traveler(data)
                    counts["travelers"] += 1
                for tour in reservation.passeiosProgramados:
                    data = tour.model_dump(mode="json")
                    data["reservation_id"] = reservation_id
                    for participant in data["participantes"]:
                        if participant["documento"] not in traveler_ids:
                            raise HTTPException(422, "Participant not registered in reservation")
                        participant["traveler_id"] = traveler_ids[participant["documento"]]
                    adapters.tour(data)
                    counts["tours"] += 1
                for accommodation in reservation.hospedagens:
                    data = accommodation.model_dump(mode="json")
                    data["reservation_id"] = reservation_id
                    adapters.accommodation(data)
                    counts["accommodations"] += 1
        return {"agency_id": agency_id, "status": "completed", "counts": counts}
    except httpx.HTTPError as exc:
        raise HTTPException(502, "Import failed in partner service") from exc
