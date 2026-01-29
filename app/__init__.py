from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

from flask import Flask

def create_app():
    app = Flask(__name__)
    return app

from .routes import bp
app.register_blueprint(bp)
