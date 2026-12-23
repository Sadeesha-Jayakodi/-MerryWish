from dotenv import load_dotenv
from flask import Flask

load_dotenv()

def create_app(overrides=None):
    from .config import Config
    from .extensions import db, limiter, migrate
    from .routes.api import api
    from .routes.errors import register_errors
    from .routes.pages import pages

    app = Flask(
         __name__,
        static_folder="../public/static",
        static_url_path="/static")
    app.config.from_object(Config)
    app.config.update(overrides or {})

    db.init_app(app)
    limiter.init_app(app)
    migrate.init_app(app,db)

    app.register_blueprint(pages)
    app.register_blueprint(api)

    register_errors(app)

    if app.config.get("TESTING"):
            with app.app_context():
                db.create_all()  # replaced by Flask-Migrate before deployment
    return app
