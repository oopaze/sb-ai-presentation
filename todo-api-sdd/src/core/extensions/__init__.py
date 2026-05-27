def register_extensions(app):
    from src.core.extensions.db import register_db
    from src.core.extensions.routes import register_routes

    register_db(app)
    register_routes(app)

    return app