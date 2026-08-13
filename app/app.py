from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
# Configuração do banco de dados local (SQLite) - Um arquivo será gerado na mesma pasta
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///financas_do_pai.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# ==========================================
# 1. CLASSES (Orientação a Objetos)
# ==========================================


class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha_hash = db.Column(
        db.String(200), nullable=False
    )  # A senha nunca é salva em texto puro

    # Relação: Um usuário pode ter várias transações
    transacoes = db.relationship("Transacao", backref="dono", lazy=True)


class Transacao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(20), nullable=False)  # Ex: 'Receita', 'Despesa'
    valor = db.Column(db.Float, nullable=False)
    descricao = db.Column(db.String(200), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    data = db.Column(db.DateTime, default=datetime.utcnow)

    # Chave Estrangeira: Liga a transação ao ID do usuário
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"), nullable=False)


# ==========================================
# 2. ROTAS (Comunicação com o Front-end)
# ==========================================


@app.route("/criar_conta", methods=["POST"])
def criar_conta():
    dados = request.get_json()

    # Criptografa a senha antes de salvar por segurança
    senha_segura = generate_password_hash(dados["senha"])

    novo_usuario = Usuario(
        nome=dados["nome"], email=dados["email"], senha_hash=senha_segura
    )

    db.session.add(novo_usuario)
    db.session.commit()

    return jsonify({"mensagem": "Conta criada com sucesso!"}), 201


@app.route("/nova_transacao", methods=["POST"])
def nova_transacao():
    dados = request.get_json()

    nova_transacao = Transacao(
        tipo=dados["tipo"],
        valor=dados["valor"],
        descricao=dados["descricao"],
        categoria=dados["categoria"],
        usuario_id=dados["usuario_id"],
    )

    db.session.add(nova_transacao)
    db.session.commit()

    return jsonify({"mensagem": "Transação salva com sucesso no banco de dados!"}), 201


@app.route("/historico/<int:usuario_id>", methods=["GET"])
def historico(usuario_id):
    # Regra de negócio: Busca no banco apenas as transações que pertencem ao pai (usuario_id)
    transacoes_banco = Transacao.query.filter_by(usuario_id=usuario_id).all()

    # Cria uma lista vazia e organiza os dados para enviar de volta ao aplicativo
    lista_formatada = []
    for transacao in transacoes_banco:
        lista_formatada.append(
            {
                "id": transacao.id,
                "tipo": transacao.tipo,
                "valor": transacao.valor,
                "descricao": transacao.descricao,
                "categoria": transacao.categoria,
                "data": transacao.data.strftime("%d/%m/%Y"),
            }
        )

    return jsonify({"transacoes_do_usuario": lista_formatada}), 200


# ==========================================
# 3. INICIALIZAÇÃO
# ==========================================

if __name__ == "__main__":
    # Cria o arquivo do banco de dados físico antes de rodar o servidor
    with app.app_context():
        db.create_all()
    # Inicia o servidor
    app.run(debug=True)
