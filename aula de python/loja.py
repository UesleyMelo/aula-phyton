# A linha abaixo importa o Flask para o projeto
from flask import Flask, render_template, request, redirect, flash, session

# A linha abaixo importa a biblioteca que faz a ação direta no banco 
from flask_sqlalchemy import SQLAlchemy

# Configuração da aplicação Flask
app = Flask(__name__)
app.secret_key = 'uesley'
app.config['SQLALCHEMY_DATABASE_URI'] = \
    '{SGBD}://{usuario}:{senha}@{servidor}/{database}'.format(
        SGBD='mysql+mysqlconnector',
        usuario='root',
        senha='1234',
        servidor='localhost',
        database='bd_loja'
    )

# Instancia o banco de dados 
db = SQLAlchemy(app)

# Classe modelo de entidade
class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome_produto = db.Column(db.String(50), nullable=False)
    marca_produto = db.Column(db.String(30), nullable=False)
    preco_produto = db.Column(db.Float, nullable=False)

    # Representação da entidade do banco 
    def __repr__(self):
        return f'<Produto {self.nome_produto}>'

@app.route('/')
def login():
    return render_template("login.html")

@app.route('/ola')
def mostra():
    return "<h1>Iniciando Projeto Flask</h1>"

@app.route('/lista')
def lista_produto():    
    if "usuario_logado" not in session or session["usuario_logado"] is None:
        return render_template("login.html")

    lista_tabela = Produto.query.order_by(Produto.id).all()
    return render_template("lista.html",
                           descricao="Aqui tem diversas marcas",
                           produtos_listado=lista_tabela) 

@app.route('/cadastra')
def cadastra():
    return render_template("cadastra.html")

@app.route("/inserir", methods=['POST'])
def adiciona_registro():
    nome = request.form['txtNome']
    marca = request.form['txtMarca']
    preco = float(request.form['txtPreco'])

    novo_prod = Produto(nome_produto=nome, marca_produto=marca, preco_produto=preco)
    db.session.add(novo_prod)
    db.session.commit()
    flash("Produto cadastrado com sucesso!")
    return redirect('/lista')

@app.route('/teste')
def teste():
    return render_template('teste.html')

# Rota para editar o produto
@app.route('/editar/<int:id>')
def editar_produto(id):
    produto = Produto.query.filter_by(id=id).first()
    return render_template('editar.html', produto_lista=produto)

# Rota para atualizar o produto
@app.route('/atualizar', methods=['POST'])
def atualizar_produto():
    produto_atualizar = Produto.query.filter_by(id=request.form['txtId']).first()
    produto_atualizar.nome_produto = request.form['txtNome']
    produto_atualizar.marca_produto = request.form['txtMarca']
    produto_atualizar.preco_produto = request.form['txtPreco']

    db.session.add(produto_atualizar)
    db.session.commit()

    return redirect('/lista')

@app.route('/excluir/<int:id>')
def excluir_produto(id):
    Produto.query.filter_by(id=id).delete()
    db.session.commit()

    return redirect('/lista')

@app.route("/login")
def logar():
    return render_template("login.html")

@app.route("/autenticar", methods=["post"])
def autenticar():
    login = request.form["txtLogin"]
    senha = request.form["txtSenha"]

    if login == "admin" and senha == "admin":
        session["usuario_logado"] = "admin"
        return redirect("/lista")
    else:
        flash('Login inválido. Verifique seu login e senha.')
        return redirect("/login")
#a rota abaixo finaliza sessao
@app.route('/sair')
def sair():
    # a palavra resevada None neste caso ela destroi a sessao
    session['usuario_logado'] = None
    return redirect ("/login")
# Linha abaixo mantém a página executando
if __name__ :
    app.run(port=8080)
