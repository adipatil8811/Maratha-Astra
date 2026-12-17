import os
from flask import Flask
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

from config import Config
from models import AdminUser, db
from routes import admin_bp, public_bp
from routes.admin import register_admin_routes
from routes.public import register_public_routes
from seed_data import seed_database
from heritage_seed import seed_heritage_database

csrf = CSRFProtect()
login_manager = LoginManager()
login_manager.login_view = "admin.login"
login_manager.login_message = "Please sign in with curator credentials to access the Admin Studio."
login_manager.login_message_category = "info"

_routes_registered = False


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(AdminUser, int(user_id))


def create_app(test_config: dict | None = None) -> Flask:
    global _routes_registered
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)
    os.makedirs(app.config["MODEL_UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["PHOTO_UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["HERITAGE_UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)

    if not _routes_registered:
        register_public_routes(public_bp)
        register_admin_routes(admin_bp)
        _routes_registered = True

    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp)

    @app.context_processor
    def inject_museum_globals():
        return {
            "museum_title": "MARATHA ASTRA",
            "museum_tagline": "Digital Preservation of Maratha History, Heroism & Heritage",
        }

    with app.app_context():
        db.create_all()
        if not app.config.get("SKIP_SEED"):
            seed_database()
            seed_heritage_database()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000, threaded=True)
