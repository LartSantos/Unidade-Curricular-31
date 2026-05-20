from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/cardapio")
def cardapio():
    return render_template("cardapio.html")


@app.route("/lanche/<nome>")
def lanche(nome):
    return render_template("lanche.html", nome=nome)


@app.route("/pedidos")
def pedidos():
    return render_template("pedidos.html")


@app.route("/cliente/<nome>/<cidade>")
def cliente(nome, cidade):
    return render_template("cliente.html", nome=nome, cidade=cidade)


@app.route("/contato")
def contato():
    return render_template("contato.html")


if __name__ == "__main__":
    app.run(debug=True)
