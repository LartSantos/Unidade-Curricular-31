from flask import Flask, render_template, request, redirect, url_for, make_response

app = Flask(__name__)


@app.route("/")
def inicio():
    nome = request.cookies.get("nome")
    email = request.cookies.get("email")
    tema = request.cookies.get("tema", "claro")
    return render_template("inicio.html", nome=nome, email=email, tema=tema)


@app.route("/salvar", methods=["POST"])
def salvar():
    nome = request.form.get("nome")
    email = request.form.get("email")

    resposta = make_response(redirect(url_for("inicio")))
    resposta.set_cookie("nome", nome, max_age=60 * 60 * 24 * 30)
    resposta.set_cookie("email", email, max_age=60 * 60 * 24 * 30)

    return resposta


@app.route("/tema")
def mudar_tema():
    tema_atual = request.cookies.get("tema", "claro")

    if tema_atual == "claro":
        novo_tema = "escuro"
    else:
        novo_tema = "claro"

    resposta = make_response(redirect(url_for("inicio")))
    resposta.set_cookie("tema", novo_tema, max_age=60 * 60 * 24 * 30)

    return resposta


@app.route("/sair")
def sair():
    resposta = make_response(redirect(url_for("inicio")))
    resposta.delete_cookie("nome")
    resposta.delete_cookie("email")
    return resposta


if __name__ == "__main__":
    app.run(debug=True)
