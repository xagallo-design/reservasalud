"""Pruebas unitarias sin base de datos, red ni reloj real."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import (
    CancelarCita,
    ConsultarHistorial,
    ReservarCita,
)
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from tests.unit.dobles import (
    NotificadorEspia,
    RelojFijo,
    RepositorioEnMemoria,
)

AHORA = datetime(2026, 11, 23, 9, 0)
LUNES_10 = "2026-11-30T10:00:00"


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reloj():
    return RelojFijo(AHORA)


@pytest.fixture
def reservar(repo, espia, reloj):
    return ReservarCita(repo, espia, reloj)


@pytest.fixture
def cancelar(repo, espia, reloj):
    return CancelarCita(repo, espia, reloj)


def test_reserva_asigna_profesional_y_notifica(reservar, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)

    assert cita.id == 1
    assert cita.profesional.nombre == "Dr. Pablo Santos"
    assert cita.fin == datetime(2026, 11, 30, 10, 30)

    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_asigna_siguiente_profesional(reservar):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    cita = reservar("B", "600111333", "dermatologia", LUNES_10)
    assert cita.profesional.nombre == "Dra. Elena Vidal"


def test_sin_disponibilidad(reservar, espia):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    reservar("B", "600111333", "dermatologia", LUNES_10)

    with pytest.raises(SinDisponibilidad):
        reservar("C", "600111444", "dermatologia", LUNES_10)

    assert len(espia.enviados) == 2


def test_cardiologia_dura_45_minutos(reservar):
    cita = reservar("A", "600111222", "cardiologia", LUNES_10)
    assert cita.fin - cita.inicio == timedelta(minutes=45)


@pytest.mark.parametrize(
    "inicio",
    [
        "2026-11-30T07:45:00",
        "2026-11-30T19:45:00",
        "2026-11-30T10:07:00",
        "2026-11-29T10:00:00",
        "2026-11-20T10:00:00",
        "fecha-invalida",
    ],
)
def test_reserva_invalida_no_notifica(reservar, espia, inicio):
    with pytest.raises(DatosNoValidos):
        reservar("A", "600111222", "dermatologia", inicio)

    assert espia.enviados == []


def test_telefono_invalido(reservar):
    with pytest.raises(DatosNoValidos):
        reservar("A", "abc", "dermatologia", LUNES_10)


def test_cancelar_cita(reservar, cancelar, repo, espia):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)

    cancelar(cita.id)

    assert repo.obtener(cita.id).estado == "cancelada"
    assert espia.enviados[-1][1] == "Cita cancelada"


def test_cancelar_dos_veces(reservar, cancelar):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    cancelar(cita.id)

    with pytest.raises(OperacionNoPermitida):
        cancelar(cita.id)


def test_cancelar_inexistente(cancelar):
    with pytest.raises(CitaNoEncontrada):
        cancelar(999)


def test_cancelar_exactamente_24_horas(reservar, cancelar, reloj, repo):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    reloj.momento = cita.inicio - timedelta(hours=24)

    cancelar(cita.id)

    assert repo.obtener(cita.id).estado == "cancelada"


def test_cancelar_con_menos_de_24_horas(reservar, cancelar, reloj):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    reloj.momento = cita.inicio - timedelta(hours=23, minutes=59)

    with pytest.raises(OperacionNoPermitida):
        cancelar(cita.id)


def test_historial_normaliza_telefono(reservar, repo):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)

    historial = ConsultarHistorial(repo)

    assert historial("600 111 222") == [cita]


def test_historial_vacio(repo):
    assert ConsultarHistorial(repo)("600111222") == []
