from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)
    r = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )
    assert r.status_code == 201
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"


def test_asigna_siguiente_profesional(cliente):
    primera = cliente.post("/citas", json=solicitud())
    segunda = cliente.post("/citas", json=solicitud())

    assert primera.status_code == 201
    assert segunda.status_code == 201
    assert primera.json()["profesional"] == "Dr. Pablo Santos"
    assert segunda.json()["profesional"] == "Dra. Elena Vidal"


def test_sin_profesionales_libres(cliente):
    assert cliente.post("/citas", json=solicitud()).status_code == 201
    assert cliente.post("/citas", json=solicitud()).status_code == 201

    r = cliente.post("/citas", json=solicitud())

    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}


def test_normaliza_telefono(cliente, buzon_sms):
    r = cliente.post(
        "/citas",
        json=solicitud(telefono="+34 600 111 222"),
    )

    assert r.status_code == 201
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 1
    assert "34600111222@sms.reservasalud.test" in str(mensajes[0])


def test_texto_sms_confirmacion(cliente, buzon_sms):
    inicio = dia_laborable()
    r = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    assert r.status_code == 201
    cita = r.json()
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 1
    assert mensajes[0]["asunto"] == "Cita confirmada"
    assert mensajes[0]["texto"] == (
        f"ReservaSalud: cita de dermatologia el "
        f"{inicio:%d/%m/%Y} a las {inicio:%H:%M} "
        f"con {cita['profesional']}. Ref. {cita['id']}"
    )


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        (
            {"especialidad": "traumatologia"},
            "Especialidad desconocida",
        ),
        (
            {"paciente": ""},
            "Faltan datos del paciente",
        ),
        (
            {"telefono": "123"},
            "Teléfono no válido",
        ),
        (
            {"telefono": "600-111-222"},
            "Teléfono no válido",
        ),
        (
            {"inicio": "fecha-incorrecta"},
            "Fecha no válida",
        ),
        (
            {"inicio": "2000-01-03T10:00:00"},
            "No se puede reservar en el pasado",
        ),
    ],
    ids=[
        "especialidad-desconocida",
        "paciente-vacio",
        "telefono-corto",
        "telefono-guiones",
        "fecha-invalida",
        "fecha-pasada",
    ],
)
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))

    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_solapamiento_comportamiento_actual(cliente):
    inicio = dia_laborable(hora=10)

    primera = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )
    segunda = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=(inicio + timedelta(minutes=15)).isoformat(),
        ),
    )

    assert primera.status_code == 201
    assert segunda.status_code == 201

    # Caracterización del defecto existente:
    # solo se comprueba la igualdad de las horas de inicio.
    assert primera.json()["profesional"] == segunda.json()["profesional"]
