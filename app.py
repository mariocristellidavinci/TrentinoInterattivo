from flask import Flask, render_template

app = Flask(__name__)



@app.route("/")
def home():
    return render_template("principale.html")

@app.route("/base")
def base():
    return render_template(
        "base.html",
        titolo = "DOLOMITI DI BRENTA",
        listaMonti = ["Brenta", "Tosa", "Ambiez", "Campanile Alto", " Grosté", "Campanile Basso", "Ghez"],
        gruppoBrenta = "gruppoBrenta.jpg",
        cimaBrenta = "cimaBrenta.jpg"
        )

@app.route("/adamello")
def adamello():
    return render_template("adamello.html")

@app.route("/bondone")
def bondone():
    return render_template("bondone.html")

@app.route("/brenta")
def brenta():
    return render_template(
        "base.html",
        titolo = "DOLOMITI DI BRENTA",
        listaMonti = ["Brenta", "Tosa", "Ambiez", "Campanile Alto", " Grosté", "Campanile Basso", "Ghez"],
        gruppoBrenta = "gruppoBrenta.jpg",
        cimaBrenta = "cimaBrenta.jpg"
        )

@app.route("/lagorai")
def lagorai():
    return render_template("lagorai.html")

@app.route("/marmolada")
def marmolada():
    return render_template("marmolada.html")

@app.route("/ortles")
def ortles():
    return render_template("ortles.html")

@app.route("/vigolana")
def vigolana():
    return render_template("vigolana.html")

if __name__ == "__main__":
    app.run(debug = True)