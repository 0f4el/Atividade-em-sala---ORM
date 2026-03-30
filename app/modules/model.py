from .db import db

# remoção de classes manual para model SQLAlchemy
class Jogo(db.Model):
    __tablename__ = 'jogos'

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    genero = db.Column(db.String(50), nullable=False)
    plataforma = db.Column(db.String(50), nullable=False)
    ano_lancamento = db.Column(db.Integer)
    desenvolvedora = db.Column(db.String(50))
    preco = db.Column(db.Float)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "plataforma": self.plataforma,
            "ano_lancamento": self.ano_lancamento,
            "desenvolvedora": self.desenvolvedora,
            "preco": self.preco
        }