from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "minha_chave_secreta_123"

usuario_correto = "robloxfan1234"
senha_correta = "gtamelhorqueroblox1"


@app.route("/")
def pagina_inicial():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    erro = None

    if request.method == "POST":
        usuario_digitado = request.form["usuario"]
        senha_digitada = request.form["senha"]

        if usuario_digitado == usuario_correto and senha_digitada == senha_correta:
            session["usuario"] = usuario_digitado
            return redirect(url_for("dashboard"))
        else:
            erro = "Usuário ou senha errado doido(a), tenta ai de novo KKKKKKK"

    return render_template("login.html", erro=erro)


@app.route("/dashboard")
def dashboard():
    if "usuario" not in session:
        return redirect(url_for("login"))

    nome = session["usuario"]
    return render_template("dashboard.html", nome=nome)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
