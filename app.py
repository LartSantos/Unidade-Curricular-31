from flask import (
    Flask,
    render_template,
    session,
    redirect,
    url_for,
    request,
    flash
)

from datetime import timedelta

app = Flask(__name__)

app.config['SECRET_KEY'] = 'chave-aula38-uc31'

app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)


PRODUTOS = [
    {'id': 1, 'nome': 'Notebook',  'preco': 3500.00},
    {'id': 2, 'nome': 'Mouse',     'preco': 80.00},
    {'id': 3, 'nome': 'Teclado',   'preco': 150.00},
    {'id': 4, 'nome': 'Monitor',   'preco': 1200.00},
    {'id': 5, 'nome': 'Headphone', 'preco': 250.00},
    {'id': 6, 'nome': 'Webcam',    'preco': 300.00},
]

@app.route('/')
def inicio():

    nome    = session.get('nome', None)
    tema    = session.get('tema', 'claro')
    idioma  = session.get('idioma', 'pt')
    visitas = session.get('visitas', 0)

    session['visitas'] = visitas + 1

    return render_template(
        'inicio.html',
        nome=nome,
        tema=tema,
        idioma=idioma,
        visitas=session['visitas']
    )


@app.route('/personalizar', methods=['GET', 'POST'])
def personalizar():

    if request.method == 'POST':

        nome = request.form.get('nome', '').strip().title()
        tema = request.form.get('tema', 'claro')
        idioma = request.form.get('idioma', 'pt')
        lembrar = request.form.get('lembrar')
        cor = request.form.get('cor', 'azul')

        if not nome:
            flash('Informe seu nome.', 'erro')
            return redirect(url_for('personalizar'))

        session['nome'] = nome
        session['tema'] = tema
        session['idioma'] = idioma
        session['cor'] = cor

        if lembrar == 'sim':
            session.permanent = True
        else:
            session.permanent = False

        flash(f'Preferências salvas, {nome}!', 'sucesso')

        return redirect(url_for('inicio'))

    return render_template(
        'personalizar.html',
        nome_atual=session.get('nome', ''),
        tema_atual=session.get('tema', 'claro'),
        idioma_atual=session.get('idioma', 'pt'),
        cor_atual=session.get('cor', 'azul')
    )


@app.route('/limpar-nome')
def limpar_nome():

    session.pop('nome', None)

    flash('Nome removido da session.', 'info')

    return redirect(url_for('inicio'))


@app.route('/limpar-tudo')
def limpar_tudo():

    session.clear()

    flash('Toda a session foi limpa.', 'info')

    return redirect(url_for('inicio'))


@app.route('/logout')
def logout():

    session.clear()

    flash('Você saiu com sucesso!', 'info')

    return redirect(url_for('inicio'))


@app.route('/visitas')
def ver_visitas():

    visitas = session.get('visitas', 0)

    return '<h2>Você visitou este site ' + str(visitas) + ' vezes.</h2><a href="/">Voltar</a>'


@app.route('/favoritos')
def favoritos():

    lista_favoritos = session.get('favoritos', [])

    return render_template(
        'favoritos.html',
        produtos=PRODUTOS,
        favoritos=lista_favoritos
    )


@app.route('/favoritos/adicionar/<int:produto_id>')
def adicionar_favorito(produto_id):

    produto_encontrado = None

    for p in PRODUTOS:
        if p['id'] == produto_id:
            produto_encontrado = p

    if produto_encontrado == None:
        flash('Produto não encontrado.', 'erro')
        return redirect(url_for('favoritos'))

    lista_favoritos = session.get('favoritos', [])

    ja_existe = False

    for item in lista_favoritos:
        if item['id'] == produto_id:
            ja_existe = True

    if ja_existe == True:
        flash(produto_encontrado['nome'] + ' já está nos favoritos!', 'info')
    else:
        novo_favorito = {
            'id': produto_encontrado['id'],
            'nome': produto_encontrado['nome'],
            'preco': produto_encontrado['preco']
        }
        lista_favoritos.append(novo_favorito)
        session['favoritos'] = lista_favoritos
        session.modified = True
        flash(produto_encontrado['nome'] + ' adicionado aos favoritos!', 'sucesso')

    return redirect(url_for('favoritos'))


@app.route('/favoritos/remover/<int:produto_id>')
def remover_favorito(produto_id):

    lista_favoritos = session.get('favoritos', [])

    nova_lista = []

    for item in lista_favoritos:
        if item['id'] != produto_id:
            nova_lista.append(item)

    session['favoritos'] = nova_lista
    session.modified = True

    flash('Produto removido dos favoritos.', 'info')

    return redirect(url_for('favoritos'))


@app.route('/favoritos/limpar')
def limpar_favoritos():

    session.pop('favoritos', None)
    session.modified = True

    flash('Lista de favoritos esvaziada!', 'info')

    return redirect(url_for('favoritos'))


@app.route('/carrinho')
def carrinho():

    carrinho_atual = session.get('carrinho', [])

    total = 0

    for item in carrinho_atual:
        total = total + (item['preco'] * item['qtd'])

    return render_template(
        'carrinho.html',
        produtos=PRODUTOS,
        carrinho=carrinho_atual,
        total=total
    )


@app.route('/carrinho/adicionar/<int:produto_id>')
def adicionar_ao_carrinho(produto_id):

    produto_encontrado = None

    for p in PRODUTOS:
        if p['id'] == produto_id:
            produto_encontrado = p

    if produto_encontrado == None:
        flash('Produto não encontrado.', 'erro')
        return redirect(url_for('carrinho'))

    carrinho_atual = session.get('carrinho', [])

    item_existente = None

    for item in carrinho_atual:
        if item['id'] == produto_id:
            item_existente = item

    if item_existente != None:
        item_existente['qtd'] = item_existente['qtd'] + 1
    else:
        novo_item = {
            'id': produto_encontrado['id'],
            'nome': produto_encontrado['nome'],
            'preco': produto_encontrado['preco'],
            'qtd': 1
        }
        carrinho_atual.append(novo_item)

    session['carrinho'] = carrinho_atual
    session.modified = True

    flash(produto_encontrado['nome'] + ' adicionado ao carrinho!', 'sucesso')

    return redirect(url_for('carrinho'))


@app.route('/carrinho/remover/<int:produto_id>')
def remover_do_carrinho(produto_id):

    carrinho_atual = session.get('carrinho', [])

    novo_carrinho = []

    for item in carrinho_atual:
        if item['id'] != produto_id:
            novo_carrinho.append(item)

    session['carrinho'] = novo_carrinho
    session.modified = True

    flash('Produto removido.', 'info')

    return redirect(url_for('carrinho'))


@app.route('/carrinho/limpar')
def limpar_carrinho():

    session.pop('carrinho', None)
    session.modified = True

    flash('Carrinho esvaziado!', 'info')

    return redirect(url_for('carrinho'))


@app.route('/debug-session')
def debug_session():

    conteudo = dict(session)

    html = '<h1>Conteúdo da Session</h1><ul>'

    for chave, valor in conteudo.items():
        html += '<li><strong>' + str(chave) + '</strong>: ' + str(valor) + '</li>'

    html += '</ul>'
    html += '<a href="/">Voltar</a>'

    return html


if __name__ == '__main__':
    app.run(debug=True)
