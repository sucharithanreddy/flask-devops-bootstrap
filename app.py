from flask import Flask, jsonify

def create_app():
    """
    Application factory function.
    This is a common pattern in production Flask apps.
    """
    app = Flask(__name__)

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "status": "success",
            "message": "Flask DevOps Bootstrap: Containerized Flask App",
            "description": "This is a simple Flask service running inside a Docker container."
        })

    @app.route("/health", methods=["GET"])
    def health_check():
        return jsonify({
            "status": "healthy",
            "service": "flask-devops-bootstrap"
        })

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000)