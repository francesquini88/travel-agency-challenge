import argparse
import json
from pathlib import Path


def generate(trips=1, reservations=1, travelers=1, tours=1, hotels=1):
    agency = {"identificacao": "AGENCIA-DEMO", "viagens": []}
    for i in range(trips):
        trip = {"nomeViagem": f"Viagem {i + 1}", "reservas": []}
        for j in range(reservations):
            people = [
                {"nome": f"Viajante {k + 1}", "documento": f"DEMO-{i}-{j}-{k}",
                 "papelNaReserva": "Participante", "email": f"demo{k}@example.com",
                 "telefone": "00000000000"}
                for k in range(travelers)
            ]
            trip["reservas"].append({
                "numeroReserva": f"RES-{i}-{j}", "dataReserva": "15/01/2024",
                "dataUltimaAtualizacao": "31/01/2024", "valorInicial": 1200,
                "valorAtual": 1500, "situacao": "Confirmada", "viajantes": people,
                "passeiosProgramados": [
                    {"nomePasseio": f"Passeio {k + 1}", "dataPasseio": "20/02/2024",
                     "participantes": [
                         {"nome": p["nome"], "documento": p["documento"],
                          "papelNoPasseio": "Participante"} for p in people
                     ]} for k in range(tours)
                ],
                "hospedagens": [
                    {"nome": f"Hotel {k + 1}", "numeroQuarto": str(k + 1),
                     "endereco": "Endereço fictício"} for k in range(hotels)
                ],
            })
        agency["viagens"].append(trip)
    return {"agencia": agency}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--trips", type=int, default=1)
    parser.add_argument("--reservations", type=int, default=1)
    parser.add_argument("--travelers", type=int, default=1)
    parser.add_argument("--tours", type=int, default=1)
    parser.add_argument("--hotels", type=int, default=1)
    parser.add_argument("--output", type=Path, default=Path("examples/generated.json"))
    args = parser.parse_args()
    if min(args.trips, args.reservations) < 1 or min(args.travelers, args.tours, args.hotels) < 0:
        parser.error("Trips and reservations must be positive; other counts cannot be negative.")
    args.output.write_text(json.dumps(generate(
        args.trips, args.reservations, args.travelers, args.tours, args.hotels
    ), ensure_ascii=False, indent=2), encoding="utf-8")
