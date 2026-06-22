from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import Config
from celery import Celery

db = SQLAlchemy()

def make_celery(app):
    celery = Celery(
        app.import_name,
        broker=app.config['CELERY_BROKER_URL'],
        backend=app.config['CELERY_RESULT_BACKEND']
    )
    celery.conf.update(app.config)
    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)
    celery.Task = ContextTask
    return celery

celery_app = None

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    
    # Initialize Celery
    global celery_app
    celery_app = make_celery(app)

    # Register Blueprints
    from app.routes.web import web_bp
    from app.routes.api import api_bp
    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp, url_prefix='/api')

    # Create DB tables
    with app.app_context():
        import app.models  # noqa: F401
        db.create_all()

    return app
