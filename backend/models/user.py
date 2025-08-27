from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):

    # --- DEFINIÇÃO DAS COLUNAS DA TABELA 'user' ---

    # cada usuário terá um 'id' único e não repetido.
    id = db.Column(db.Integer, primary_key=True)

    # unique=True garante que não pode haver dois usuários com o mesmo username.
    username = db.Column(db.String(80), unique=True, nullable=False)

    # O mesmo que o username, mas com um limite maior de caracteres.
    email = db.Column(db.String(120), unique=True, nullable=False)

    # Esta coluna irá armazenar a senha do usuário DEPOIS de ser criptografada.
    password_hash = db.Column(db.String(128))

    def __repr__(self):
        return f'<User {self.username}>'
