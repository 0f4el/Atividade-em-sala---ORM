from flask import Blueprint, jsonify, request
from .model import Jogo
from . import repository as repo

bp = Blueprint('jogos', __name__)

# GET - LISTAR TODOS
@bp.route('/jogos', methods=['GET'])
def listar():
    jogos = repo.listar_jogos()
    return jsonify([j.to_dict() for j in jogos])

# GET - LISTAR TODOS
@bp.route('/jogos/<int:id>', methods=['GET'])
def buscar(id):
    jogo = repo.buscar_por_id(id)
    if jogo:
        return jsonify(jogo.to_dict())
    return jsonify({"erro": "Não encontrado"}), 404

# POST - INSERIR
@bp.route('/jogos', methods=['POST'])
def criar():
    dados = request.get_json()
    jogo = Jogo(**dados)
    repo.inserir(jogo)
    return jsonify({"mensagem": "Criado"}), 201

# PUT - ATUALIZAR
@bp.route('/jogos/<int:id>', methods=['PUT'])
def atualizar(id):
    jogo = repo.buscar_por_id(id)
    if not jogo:
        return jsonify({"erro": "Não encontrado"}), 404

    dados = request.get_json()
    for key, value in dados.items():
        setattr(jogo, key, value)

    repo.atualizar()
    return '', 204

# DELETE - REMOVER
@bp.route('/jogos/<int:id>', methods=['DELETE'])
def deletar(id):
    jogo = repo.buscar_por_id(id)
    if not jogo:
        return jsonify({"erro": "Não encontrado"}), 404

    repo.deletar(jogo)
    return jsonify({"mensagem": f"{jogo.titulo} removido"})