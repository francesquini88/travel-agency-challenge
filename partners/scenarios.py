import threading
import time
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/_simulation", include_in_schema=False)
Entity = Literal["agencies", "trips", "reservations", "travelers", "tours", "accommodations"]
lock = threading.Lock()
rules = {}
calls = {}


class Scenario(BaseModel):
    delay_ms: int = Field(default=150, ge=0, le=60000)
    unavailable: bool = False
    fail_every: int = Field(default=0, ge=0)
    fail_next: int = Field(default=0, ge=0)


@router.put("/{entity}")
def configure(entity: Entity, scenario: Scenario):
    with lock:
        rules[entity] = scenario.model_dump()
        calls[entity] = 0
    return {"entity": entity, **scenario.model_dump()}


@router.get("")
def inspect():
    with lock:
        return {"rules": {key: value.copy() for key, value in rules.items()},
                "calls": calls.copy()}


@router.delete("")
def reset():
    with lock:
        rules.clear()
        calls.clear()
    return {"status": "reset"}


def apply_scenario(entity):
    with lock:
        rule = rules.setdefault(entity, Scenario().model_dump())
        calls[entity] = calls.get(entity, 0) + 1
        delay = rule["delay_ms"]
        fail = rule["unavailable"] or (
            rule["fail_every"] > 0 and calls[entity] % rule["fail_every"] == 0
        )
        if rule["fail_next"] > 0:
            rule["fail_next"] -= 1
            fail = True
    time.sleep(delay / 1000)
    if fail:
        raise HTTPException(503, "Service temporarily unavailable")
