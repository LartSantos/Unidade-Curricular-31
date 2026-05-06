from flask import Flask

app = Flask(__name__)

@app.route('/ola/<nome>')
def saudacao(nome):
    mensagem = 'Olá, ' + nome + '! Seja bem-vindo ao sistema.'
    return mensagem

@app.route('/calculo/<int:n1>/<int:n2>')
def calculo(n1, n2):
    soma = n1 + n2
    mensagem = 'A soma de ' + str(n1) + ' + ' + str(n2) + ' é ' + str(soma)
    return mensagem

@app.route('/idade/<nome>/<int:idade>')
def verificar_idade(nome, idade):
    if idade >= 18:
        mensagem = nome + ' é maior de idade.'
    else:
        mensagem = nome + ' é menor de idade.'
    return mensagem

@app.route('/produto/<nome>/<float:preco>')
def produto(nome, preco):
    mensagem = 'O produto ' + nome + ' custa R$ ' + str(preco)
    return mensagem

@app.route('/repetir/<palavra>/<int:vezes>')
def repetir(palavra, vezes):
    resultado = ''
    for i in range(vezes):
        resultado = resultado + palavra + ' '
    return resultado

if __name__ == '__main__':
    app.run(debug=True)