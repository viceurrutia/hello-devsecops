from app.app import app, saludo


def test_saludo_por_defecto():
    assert saludo() == "Hello World, Mundo!"


def test_saludo_con_nombre():
    assert saludo("DevSecOps") == "Hello World, DevSecOps!"


def test_endpoint_raiz():
    cliente = app.test_client()
    r = cliente.get("/")
    assert r.status_code == 200
    assert b"Hello World" in r.data


def test_endpoint_health():
    r = app.test_client().get("/health")
    assert r.get_json() == {"status": "ok"}
