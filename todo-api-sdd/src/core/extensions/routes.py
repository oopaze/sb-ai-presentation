def register_routes(app):
    from src.modules.health.router import register_health_routes
    from src.modules.todo.router import register_todo_routes
    from src.modules.auth.router import register_auth_routes

    register_health_routes(app)
    register_todo_routes(app)
    register_auth_routes(app)

    return app