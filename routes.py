#import Blueprint from flask module
from flask import Blueprint

# Create a Blueprint for routes
routes_bp = Blueprint('routes', __name__)

@routes_bp.route('/hola_mundo', methods=['GET'])
def hola_mundo() -> dict:
    """
    Un endpoint de saludo en español.
    ---
    tags:
      - Greetings
    responses:
      200:
        description: Un mensaje de saludo.
        schema:
          type: object
          properties:
            mensaje:
              type: string
              example: ¡Hola, Mundo!
    """
    return {"mensaje": "¡Hola, Mundo!"}, 200