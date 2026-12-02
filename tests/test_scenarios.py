from unittest.mock import patch

import pytest
from fastapi import HTTPException

from partners.scenarios import Scenario, apply_scenario, configure, reset
from scripts.generate_batch import generate
from app.models import Batch


def test_generated_batch():
    batch = Batch.model_validate(generate(2, 3, 2, 1, 0))
    assert len(batch.agencia.viagens) == 2
    assert len(batch.agencia.viagens[0].reservas) == 3
    assert batch.agencia.viagens[0].reservas[0].hospedagens == []


def test_simulator_failure_and_reset():
    reset()
    try:
        configure("reservations", Scenario(delay_ms=0, fail_next=1, fail_every=3))
        with patch("partners.scenarios.time.sleep"):
            with pytest.raises(HTTPException) as error:
                apply_scenario("reservations")
            assert error.value.status_code == 503
            apply_scenario("reservations")
            with pytest.raises(HTTPException):
                apply_scenario("reservations")
            reset()
            apply_scenario("reservations")
    finally:
        reset()
