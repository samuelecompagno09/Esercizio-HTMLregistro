from flask import Flask, render_template, request

app = Flask(__name__)


@app.context_processor
def inject_menu():
    voci_menu = [
        {"etichetta": "Home", "endpoint": "homepage"},
        {"etichetta": "Calendario", "endpoint": "calendario"},
        {"etichetta": "Utente", "endpoint": "utente"},
        {"etichetta": "Voti", "endpoint": "voti"},
        {"etichetta": "Notizie", "endpoint": "notizie"},
    ]
    return {"menu": voci_menu}


@app.route("/")
def homepage():
    return render_template("index.html")


@app.route("/calendario")
def calendario():
    return render_template("calendario.html")


@app.route("/notizie")
def notizie():
    return render_template("notizie.html")


@app.route("/registro-elettronico")
def registro_elettronico():
    return render_template("registro-elettronico.html")


@app.route("/registro")
def registro():
    return render_template("registro.html")


@app.route("/voti")
def voti():
    return render_template("voti.html")


@app.route("/utente", methods=["GET", "POST"])
def utente():
    nome = None
    classe = None
    scuola = None

    if request.method == "POST":
        nome = request.form.get("nome")
        classe = request.form.get("classe")
        scuola = request.form.get("scuola")

    return render_template("utente.html", nome=nome, classe=classe, scuola=scuola)


if __name__ == "__main__":
    app.run(debug=True)

