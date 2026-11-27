from flask import Flask

app = Flask(__name__)


def saludo(nombre: str = "Mundo") -> str:
    return f"Hello World, {nombre}!"


@app.route("/")
def index():
    return saludo()


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
