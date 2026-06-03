from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def pagina_inicial():
    return render_template('index.html')


@app.route('/resultado')
def pagina_resultado():
    nome   = request.args.get('nome')
    email  = request.args.get('email')
    cidade = request.args.get('cidade')

    return render_template(
        'resultado.html',
        nome=nome,
        email=email,
        cidade=cidade,
    )


if __name__ == '__main__':
    app.run(debug=True)
