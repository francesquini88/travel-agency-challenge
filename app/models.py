from decimal import Decimal

from pydantic import BaseModel, Field


class Traveler(BaseModel):
    nome: str
    documento: str
    papelNaReserva: str
    email: str
    telefone: str


class Participant(BaseModel):
    nome: str
    documento: str
    papelNoPasseio: str


class Tour(BaseModel):
    nomePasseio: str
    dataPasseio: str
    participantes: list[Participant]


class Accommodation(BaseModel):
    nome: str
    numeroQuarto: str
    endereco: str


class Reservation(BaseModel):
    numeroReserva: str
    dataReserva: str
    dataUltimaAtualizacao: str
    valorInicial: Decimal
    valorAtual: Decimal
    situacao: str
    viajantes: list[Traveler]
    passeiosProgramados: list[Tour]
    hospedagens: list[Accommodation] = Field(default_factory=list)


class Trip(BaseModel):
    nomeViagem: str
    reservas: list[Reservation] = Field(min_length=1)


class Agency(BaseModel):
    identificacao: str
    viagens: list[Trip] = Field(min_length=1)


class Batch(BaseModel):
    agencia: Agency
