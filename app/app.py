from flask import Flask, jsonify, request


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok"), 200

    @app.get("/greet")
    def greet():
        name = request.args.get("name", "").strip()
        if not name:
            return jsonify(error="query parameter 'name' is required"), 400
        if len(name) > 50:
            return jsonify(error="name must be 50 characters or fewer"), 400
        return jsonify(message=f"Hello, {name}!"), 200

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
