from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def cadastro():

    erros = []
    dados = {}

    if request.method == "POST":

        # pegando os dados do formulario
        nome = request.form.get("nome", "")
        email = request.form.get("email", "")
        telefone = request.form.get("telefone", "")
        cpf = request.form.get("cpf", "")
        cidade = request.form.get("cidade", "")
        estado = request.form.get("estado", "")
        curso = request.form.get("curso", "")
        idade = request.form.get("idade", "")
        senha = request.form.get("senha", "")

        # tirando os espacos com strip()
        nome = nome.strip()
        email = email.strip()
        telefone = telefone.strip()
        cpf = cpf.strip()
        cidade = cidade.strip()
        estado = estado.strip()
        curso = curso.strip()
        idade = idade.strip()
        senha = senha.strip()

        # tratamento do nome com title()
        nome = nome.title()

        # tratamento do email com lower()
        email = email.lower()

        # tratamento do telefone removendo os caracteres especiais
        telefone = telefone.replace("(", "")
        telefone = telefone.replace(")", "")
        telefone = telefone.replace(" ", "")
        telefone = telefone.replace("-", "")

        # tratamento do cpf removendo pontos e traço
        cpf = cpf.replace(".", "")
        cpf = cpf.replace("-", "")

        # ---- validações ----

        # verifica se algum campo ta vazio
        if nome == "" or email == "" or telefone == "" or cpf == "" or cidade == "" or estado == "" or curso == "" or idade == "" or senha == "":
            erros.append("Preencha todos os campos obrigatórios.")

        # valida o nome
        if nome != "" and len(nome) < 8:
            erros.append("Nome inválido.")

        # valida o email
        if email != "":
            if "@" not in email or ".com" not in email:
                erros.append("E-mail inválido.")

        # valida o telefone
        if telefone != "" and len(telefone) != 11:
            erros.append("Telefone inválido.")

        # valida o cpf
        if cpf != "" and len(cpf) != 11:
            erros.append("CPF inválido.")

        # valida a cidade
        if cidade != "" and len(cidade) < 3:
            erros.append("Cidade inválida.")

        # valida o estado
        if estado != "" and len(estado) != 2:
            erros.append("Estado inválido.")

        # valida a idade
        if idade != "":
            if idade.isdigit() == False:
                erros.append("Idade inválida.")
            else:
                if int(idade) < 16:
                    erros.append("Idade inválida.")

        # valida a senha
        if senha != "":
            if len(senha) < 8:
                erros.append("Senha muito fraca.")
            else:
                # verifica se tem pelo menos 1 numero na senha
                tem_numero = False
                for letra in senha:
                    if letra.isdigit():
                        tem_numero = True
                if tem_numero == False:
                    erros.append("Senha muito fraca.")

        # se nao tiver erros exibe o cadastro
        if len(erros) == 0:
            dados = {
                "nome": nome,
                "email": email,
                "telefone": telefone,
                "cpf": cpf,
                "cidade": cidade,
                "estado": estado,
                "curso": curso,
                "idade": idade,
            }

    return render_template("index.html", erros=erros, dados=dados)


if __name__ == "__main__":
    app.run(debug=True)
