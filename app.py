from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("principale.html")

@app.route("/test")
def test():
    return render_template("mappaTest.html")

@app.route("/adamello")
def adamello():
    return render_template("adamello.html")

@app.route("/bondone")
def bondone():
    return render_template("bondone.html")

@app.route("/brenta")
def brenta():
    return render_template(
        "baseGruppo.html",
        titolo = "DOLOMITI DI BRENTA",
        listaMonti = ["Brenta", "Tosa", "Ambiez", "Ghez"],
        banner = "gruppoBrenta.jpg",
        cimaBrenta = "cimaBrenta.jpg"
        )

@app.route("/brenta/tosa")
def tosa():
    return render_template(
        "baseGruppo.html",
        titolo = "TOSA",
        banner = "gruppoBrenta.jpg",
        cimaBrenta = "cimaBrenta.jpg"
        )
@app.route("/brenta/ambiez")
def ambiez():
    return render_template(
        "baseGruppo.html",
        titolo = "AMBIEZ",
        banner = "gruppoBrenta.jpg",
        cimaBrenta = "cimaBrenta.jpg"
        )
@app.route("/brenta/ghez")
def ghez():
    return render_template(
        "baseGruppo.html",
        titolo = "GHEZ",
        banner = "gruppoBrenta.jpg",
        cimaBrenta = "cimaBrenta.jpg"
        )


@app.route("/lagorai")
def lagorai():
    return render_template("baseGruppo.html")

@app.route("/marmolada")
def marmolada():
    return render_template("baseGruppo.html")

@app.route("/ortles")
def ortles():
    return render_template("baseGruppo.html")

@app.route("/vigolana")
def vigolana():
    return render_template("baseGruppo.html")

if __name__ == "__main__":
    app.run(debug = True)