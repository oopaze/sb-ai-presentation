from flask import Flask

from src.core.extensions import register_extensions


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "dev-secret-change-in-prod"

    if test_config:
        app.config.update(test_config)

    register_extensions(app)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(port=8000)
