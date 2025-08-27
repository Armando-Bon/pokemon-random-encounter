import os
from flask import Flask, jsonify
from dotenv import load_dotenv
from models.user import db
from routes.encontro import encontro_bp 
from routes.auth import auth_bp, bcrypt 
from flask_jwt_extended import JWTManager

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

def create_app():
    """
    Função de fábrica para criar e configurar a aplicação Flask.
    """
    app = Flask(__name__)

    # --- Configurações da Aplicação ---
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///project.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Carrega a chave secreta JWT a partir da variável de ambiente.
    jwt_secret = os.getenv("JWT_SECRET_KEY")
    if not jwt_secret:
        raise ValueError("A variável de ambiente JWT_SECRET_KEY não foi definida.")
    app.config['JWT_SECRET_KEY'] = jwt_secret

    # --- Inicialização das Extensões ---
    db.init_app(app)
    bcrypt.init_app(app)
    jwt = JWTManager(app)

    # --- Registro dos Blueprints ---
    app.register_blueprint(encontro_bp)
    app.register_blueprint(auth_bp)

    # --- Rota Principal (Opcional) ---
    @app.route("/")
    def home():
        return jsonify({"message": "API do Pokémon Random Encounter está rodando!"})

    return app

# --- Bloco de Execução Principal ---
if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True)
