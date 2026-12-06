from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "estado", "detalle"),
    [
        (7, 45, 422, "Fuera del horario de consulta"),
        (8, 0, 201, None),
        (8, 15, 201, None),
        (19, 15, 201, None),
        (19, 30, 201, None),
        (19, 45, 422, "Fuera del horario de consulta"),
        (10, 7, 422, "Las citas empiezan cada 15 minutos"),
    ],
    ids=[
        "07:45",
        "08:00",
        "08:15",
        "19:15",
        "19:30",
        "19:45",
        "10:07",
    ],
)
def test_limites_horario(cliente, hora, minuto, estado, detalle):
    inicio = dia_laborable(hora=hora, minuto=minuto)
    r = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    assert r.status_code == estado
    if detalle is not None:
        assert r.json() == {"detail": detalle}


@pytest.mark.parametrize("dia", [5, 6], ids=["sabado", "domingo"])
def test_fin_de_semana(cliente, dia):
    inicio = dia_laborable(dias_vista=14)
    inicio += timedelta(days=dia - inicio.weekday())

    r = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}


def test_cardiologia_ultimo_inicio_permitido(cliente):
    inicio = dia_laborable(hora=19, minuto=30)

    r = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )

    assert r.status_code == 201
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()
    assert r.json()["fin"].endswith("20:15:00")
