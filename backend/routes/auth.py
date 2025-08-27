from flask import request, jsonify, Blueprint
from models.user import db, User
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token

# Inicializa o Bcrypt
bcrypt = Bcrypt()
auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    # Pega os dados do corpo da requisição (JSON)
    data = request.get_json()
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    # Validação simples
    if not username or not email or not password:
        return jsonify({"error": "Dados incompletos"}), 400

    # Verifica se o usuário ou email já existem
    if User.query.filter_by(email=email).first() or User.query.filter_by(username=username).first():
        return jsonify({"error": "Usuário ou email já cadastrado"}), 409

    # Criptografa a senha antes de salvar
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

    # Cria a nova instância de usuário e salva no banco
    new_user = User(username=username, email=email, password_hash=hashed_password)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": f"Usuário {username} criado com sucesso!"}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Dados incompletos"}), 400

    # Procura o usuário pelo email
    user = User.query.filter_by(email=email).first()

    # Verifica se o usuário existe E se a senha está correta
    if user and bcrypt.check_password_hash(user.password_hash, password):
        # Gera o token de acesso JWT que será usado para proteger outras rotas
        access_token = create_access_token(identity=user.id)
        return jsonify(access_token=access_token)

    return jsonify({"error": "Credenciais inválidas"}), 401
