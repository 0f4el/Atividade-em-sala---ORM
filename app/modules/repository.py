from .db import db
from .model import Jogo

# Lógica de acesso ao banco movida para repository
# API não conhece SQL ou session diretamente

def listar_jogos():
    return Jogo.query.all()

def buscar_por_id(id):
    return Jogo.query.get(id)

def inserir(jogo):
    db.session.add(jogo)
    db.session.commit()

def atualizar():
    db.session.commit()  # SQLAlchemy já rastreia alterações

def deletar(jogo):
    db.session.delete(jogo)
    db.session.commit()