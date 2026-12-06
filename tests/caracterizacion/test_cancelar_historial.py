from tests.caracterizacion.conftest import dia_laborable, solicitud


def reservar_cita(cliente, **cambios):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 201
    return r.json()


def test_cancelar_cita_envia_sms(cliente, buzon_sms):
    cita = reservar_cita(cliente)

    r = cliente.delete(f"/citas/{cita['id']}")

    assert r.status_code == 204
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 2
    assert mensajes[-1]["asunto"] == "Cita cancelada"
    assert mensajes[-1]["para"] == "34600111222@sms.reservasalud.test"


def test_cancelar_dos_veces(cliente):
    cita = reservar_cita(cliente)

    assert cliente.delete(f"/citas/{cita['id']}").status_code == 204

    r = cliente.delete(f"/citas/{cita['id']}")

    assert r.status_code == 409
    assert r.json() == {"detail": "La cita ya estaba cancelada"}


def test_cancelar_cita_inexistente(cliente):
    r = cliente.delete("/citas/999999")

    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_cancelar_libera_hueco(cliente):
    primera = reservar_cita(cliente)

    assert cliente.delete(f"/citas/{primera['id']}").status_code == 204

    segunda = reservar_cita(cliente)

    assert segunda["profesional"] == primera["profesional"]
    assert segunda["inicio"] == primera["inicio"]


def test_historial_ordenado_y_con_estado(cliente):
    posterior = reservar_cita(
        cliente,
        inicio=dia_laborable(hora=11).isoformat(),
    )
    anterior = reservar_cita(
        cliente,
        inicio=dia_laborable(hora=9).isoformat(),
    )

    assert cliente.delete(f"/citas/{posterior['id']}").status_code == 204

    r = cliente.get("/pacientes/+34600111222/citas")

    assert r.status_code == 200
    historial = r.json()
    assert len(historial) == 2
    assert historial[0]["id"] == anterior["id"]
    assert historial[0]["estado"] == "activa"
    assert historial[1]["id"] == posterior["id"]
    assert historial[1]["estado"] == "cancelada"


def test_historial_sin_citas(cliente):
    r = cliente.get("/pacientes/+34600999999/citas")

    assert r.status_code == 200
    assert r.json() == []


def test_especialidades_y_duraciones(cliente):
    r = cliente.get("/especialidades")

    assert r.status_code == 200
    assert r.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]
