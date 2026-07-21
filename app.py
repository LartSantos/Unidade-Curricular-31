from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

ARQUIVO_JSON = "livros.json"


# Função para ler os livros do arquivo JSON
def ler_livros():
    # Se o arquivo não existir, cria ele com uma lista vazia
    if not os.path.exists(ARQUIVO_JSON):
        with open(ARQUIVO_JSON, "w") as arquivo:
            json.dump([], arquivo)

    with open(ARQUIVO_JSON, "r") as arquivo:
        livros = json.load(arquivo)
    return livros


# Função para salvar os livros no arquivo JSON
def salvar_livros(livros):
    with open(ARQUIVO_JSON, "w") as arquivo:
        json.dump(livros, arquivo, indent=4)


# Página inicial - formulário de cadastro
@app.route("/", methods=["GET", "POST"])
def cadastro():
    erro = None

    if request.method == "POST":
        titulo = request.form["titulo"]
        autor = request.form["autor"]
        ano = request.form["ano"]
        categoria = request.form["categoria"]
        quantidade = request.form["quantidade"]

        # Validação: campos vazios
        if titulo == "" or autor == "" or ano == "" or categoria == "" or quantidade == "":
            erro = "Todos os campos devem ser preenchidos."
            return render_template("cadastro.html", erro=erro)

        # Validação: ano deve ser numérico
        if not ano.isdigit():
            erro = "O ano deve conter apenas números."
            return render_template("cadastro.html", erro=erro)

        # Validação: quantidade deve ser número inteiro maior que zero
        if not quantidade.isdigit() or int(quantidade) <= 0:
            erro = "A quantidade deve ser um número inteiro maior que zero."
            return render_template("cadastro.html", erro=erro)

        # Criando o dicionário do novo livro
        novo_livro = {
            "titulo": titulo,
            "autor": autor,
            "ano": int(ano),
            "categoria": categoria,
            "quantidade": int(quantidade)
        }

        livros = ler_livros()
        livros.append(novo_livro)
        salvar_livros(livros)

        return redirect(url_for("listar_livros"))

    return render_template("cadastro.html", erro=erro)


# Página de listagem de livros
@app.route("/livros")
def listar_livros():
    livros = ler_livros()
    return render_template("livros.html", livros=livros)


# Página de busca de livros pelo título
@app.route("/buscar", methods=["GET", "POST"])
def buscar_livro():
    resultado = None
    encontrado = True

    if request.method == "POST":
        titulo_busca = request.form["titulo"]
        livros = ler_livros()

        resultado = None
        for livro in livros:
            # ignorando maiúsculas e minúsculas
            if livro["titulo"].lower() == titulo_busca.lower():
                resultado = livro
                break

        if resultado is None:
            encontrado = False

    return render_template("buscar.html", resultado=resultado, encontrado=encontrado)


# Página de edição de um livro
@app.route("/editar/<int:indice>", methods=["GET", "POST"])
def editar_livro(indice):
    livros = ler_livros()
    erro = None

    # Verifica se o índice existe na lista
    if indice < 0 or indice >= len(livros):
        return redirect(url_for("listar_livros"))

    livro = livros[indice]

    if request.method == "POST":
        titulo = request.form["titulo"]
        autor = request.form["autor"]
        ano = request.form["ano"]
        categoria = request.form["categoria"]
        quantidade = request.form["quantidade"]

        if titulo == "" or autor == "" or ano == "" or categoria == "" or quantidade == "":
            erro = "Todos os campos devem ser preenchidos."
            return render_template("editar.html", livro=livro, indice=indice, erro=erro)

        if not ano.isdigit():
            erro = "O ano deve conter apenas números."
            return render_template("editar.html", livro=livro, indice=indice, erro=erro)

        if not quantidade.isdigit() or int(quantidade) <= 0:
            erro = "A quantidade deve ser um número inteiro maior que zero."
            return render_template("editar.html", livro=livro, indice=indice, erro=erro)

        # Atualiza os dados do livro
        livros[indice] = {
            "titulo": titulo,
            "autor": autor,
            "ano": int(ano),
            "categoria": categoria,
            "quantidade": int(quantidade)
        }

        salvar_livros(livros)
        return redirect(url_for("listar_livros"))

    return render_template("editar.html", livro=livro, indice=indice, erro=erro)


# Rota para excluir um livro
@app.route("/excluir/<int:indice>")
def excluir_livro(indice):
    livros = ler_livros()

    if 0 <= indice < len(livros):
        livros.pop(indice)
        salvar_livros(livros)

    return redirect(url_for("listar_livros"))


if __name__ == "__main__":
    app.run(debug=True)
