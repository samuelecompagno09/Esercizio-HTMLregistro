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


@app.route("/voti", methods=["GET", "POST"])
def voti():
    ita = None
    sci = None
    mate = None
    fis = None
    inf = None
    sto = None
    fil = None
    mot = None
    art = None
    ing = None
    dir = None

    if request.method == "POST":
        ita = request.form.get("ita")
        sci = request.form.get("sci")
        mate = request.form.get("mate")
        fis = request.form.get("fis")
        inf = request.form.get("inf")
        sto = request.form.get("sto")
        fil = request.form.get("fil")
        mot = request.form.get("mot")
        art = request.form.get("art")
        ing = request.form.get("ing")
        dir = request.form.get("dir")

    return render_template(
        "voti.html",
        ita=ita, sci=sci, mate=mate, fis=fis, inf=inf,
        sto=sto, fil=fil, mot=mot, art=art, ing=ing, dir=dir
    )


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
