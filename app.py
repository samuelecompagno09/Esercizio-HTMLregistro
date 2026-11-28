from flask import Flask, render_template
app=Flask(__name__)
@app.route("/")
def homepage():
    return render_template("registro.html")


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


@app.route("/utente")
def utente():
    return render_template("utente.html")


@app.route("/voti")
def voti():
    return render_template("voti.html")




if __name__=='__main__':
    app.run(debug=True)
