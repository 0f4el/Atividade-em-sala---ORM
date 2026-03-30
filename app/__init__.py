from flask import Flask
from app.modules.db import db
from app.modules.routes import bp
from app.settings.config import Config

def create_app():
    app = Flask(__name__)
    
    # Configura SQLAlchemy via Flask
    app.config['SQLALCHEMY_DATABASE_URI'] = Config.SQLALCHEMY_DATABASE_URI
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = Config.SQLALCHEMY_TRACK_MODIFICATIONS

    db.init_app(app)  # inicia SQLAlchemy com Flask

    app.register_blueprint(bp)
    return app