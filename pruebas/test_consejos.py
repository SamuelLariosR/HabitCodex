# Pruebas del consejo al azar del pie de pagina (version 0.2).

import pytest

from datos.conexion import obtener_conexion
from datos.usuarios_datos import guardar_usuario
from logica.consejos import CONSEJOS, consejo_al_azar
from logica.usuarios import hash_contrasena
from web import create_app

CONTRASENA = "mi-clave-larga"


def test_hay_cinco_consejos_sin_vacios_ni_repetidos():
    assert len(CONSEJOS) == 5
    assert all(consejo.strip() for consejo in CONSEJOS)
    assert len(set(CONSEJOS)) == 5


def test_consejo_al_azar_devuelve_uno_de_la_lista():
    for _ in range(50):
        assert consejo_al_azar() in CONSEJOS


def test_consejo_al_azar_usa_la_eleccion_recibida():
    assert consejo_al_azar(lambda lista: lista[2]) == CONSEJOS[2]


def test_con_muchas_llamadas_salen_los_cinco():
    vistos = {consejo_al_azar() for _ in range(500)}
    assert vistos == set(CONSEJOS)


@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("SECRET_KEY", "clave-de-pruebas")
    monkeypatch.setenv("DATABASE_URL", str(tmp_path / "consejos.db"))
    aplicacion = create_app()
    aplicacion.config["TESTING"] = True
    return aplicacion


def _hay_consejo_en_el_pie(html):
    pie = html.split("<footer", 1)[1]
    return any(consejo in pie for consejo in CONSEJOS)


def test_el_login_muestra_un_consejo_en_el_pie(app):
    respuesta = app.test_client().get("/login")
    assert respuesta.status_code == 200
    assert _hay_consejo_en_el_pie(respuesta.get_data(as_text=True))


def test_la_principal_muestra_un_consejo_en_el_pie(app):
    conexion = obtener_conexion(app.config["DATABASE_PATH"])
    try:
        guardar_usuario(
            conexion,
            "Ana",
            "ana@x.com",
            hash_contrasena(CONTRASENA),
            "2026-12-01T10:00:00",
        )
    finally:
        conexion.close()

    cliente = app.test_client()
    respuesta = cliente.post(
        "/login",
        data={"correo": "ana@x.com", "contrasena": CONTRASENA},
        follow_redirects=True,
    )
    html = respuesta.get_data(as_text=True)
    assert "Crea tu primer hábito" in html
    assert _hay_consejo_en_el_pie(html)
