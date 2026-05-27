


def register_health_routes(app):    
    from src.modules.health.container import container
    from flask import Blueprint
    
    health_bp = Blueprint("health_bp", __name__)
    health_bp.add_url_rule("get", "/check", view_func=container.check_health_use_case())
    
    app.register_blueprint(health_bp, url_prefix="/health")