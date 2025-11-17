from flask import Flask, render_template, request


app = Flask(__name__)

@app.route("/")
def get_home():
    return render_template("home.html", nome_pag="Home")

@app.route("/33")
def get_33():
    return render_template("33.html", nome_pag="Clair Obscur Soundtrack")

@app.route("/hades")
def get_hades():
    return render_template("hades.html", nome_pag="Hades Soundtrack")

@app.route("/playlists")
def get_playlists():
    return render_template("playlists.html", nome_pag="Playlists")

@app.route("/faixas")
def get_faixas():
    return render_template("faixas.html", nome_pag="Faixas")

@app.route("/artistas")
def get_artistas():
    return render_template("artistas.html", nome_pag="Artistas")

