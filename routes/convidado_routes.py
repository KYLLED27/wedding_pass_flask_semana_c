from flask import Blueprint, jsonify, request
from services import convidado_service
from utils.responses import success, error

convidado_bp = Blueprint("convidados", __name__)

@convidado_bp.route("/convidados", methods=["GET"])
def listar():
    return jsonify(success(convidado_service.listar()))

@convidado_bp.route("/convidados/<int:id>", methods=["GET"])
def buscar():
    convidado = convidado_service.buscar(id)
    
    if not convidado:
        return jsonify(error("Convidado não encontrado")), 404
    
    return jsonify(success(convidado))

@convidado_bp.route("/convidados", methods=["POST"])
def cadastrar():
    dados = request.get_json()

    if not dados:
        return jsonify(error("JSON não enviado")), 400

    convidado, erros, status = convidado_service.cadastrar(dados)

    if erros:
        return jsonify(error("Erro ao cadastrar convidado", erros)), status

    return jsonify(success(convidado, "Convidado cadastrado com sucesso")), status

@convidado_bp.route("/convidados/<int:id>", methods=["PUT"])
def atualizar(id):
    dados = request.get_json()
    
    if not dados:
        return jsonify(error("JSON não enviado")), 400
    
    convidado, erros, status = convidado_service.atualizar(id, dados)
    
    if erros:
        return jsonify(error("Erro ao atualizar convidado", erros)), status
    
    return jsonify(success(convidado, "Convidado atualizado com sucesso"))

@convidado_bp.route("/convidados/<int:id>", methods=["DELETE"])
def excluir(id):
    ok, erros, status = convidado_service.excluir(id)
    
    if erros:
        return jsonify(error("Erro ao excluir convidado", erros)), status
    
    return jsonify(success(None, "Convidado removido com sucesso"))

@convidado_bp.route("/convidados/<int:id>", methods=["POST"])
def checkin(id):
    convidado, erros, status = convidado_service.checkin(id)
    
    if erros:
        return jsonify(error("Erro ao realizar Check-in", erros)),status
    
    return jsonify(success(convidado, "checkin realizado com sucesso"))

@convidado_bp.route("/relatorio", methods=["GET"])
def relatorio():
    return jsonify(success(convidado_service.relatorio))
    
    