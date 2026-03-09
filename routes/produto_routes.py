from flask import Blueprint, request
from controllers.produto_controller import create_produto

produto_routes = Blueprint('produto_routes', __name__)

@produto_routes.route('/produtos', methods=['POST'])
def produtos_post():
    produto_data = request.json
    return create_produto(request.json)