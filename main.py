from flasgger import Swagger
from flask import Flask
from routes import routes_bp


app = Flask(__name__)
app.register_blueprint(routes_bp)

swagger = Swagger(app, template={
    "info": {
        "title": "My Flask API",
        "description": "An example API using Flask and Swagger",
        "version": "1.0.0"
    },
    "tags": [
        {
            "name": "Greetings",
            "description": "Endpoints for greeting users"
        }
    ]
})

@app.route('/hello/<name>', methods=['GET'])
def hello_name(name):
    """
    A greeting endpoint.
    ---
    tags:
      - Greetings
    parameters:
      - name: name
        in: path
        type: string
        required: true
        description: The name to greet.
    responses:
      200:
        description: A greeting message.
        schema:
          type: object
          properties:
            message:
              type: string
              example: Hello, John!
      500:
        description: Internal Server Error
    """
    try:
        if not name.isalpha():
            raise ValueError("Name must contain only alphabetic characters.")

    except ValueError as e:
        return {"error": str(e)}, 500

    return {"message": f"Hello, {name}!"}, 200


if __name__ == "__main__":
    app.run(debug=True)