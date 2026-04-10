import os
from flask import Flask
from flask_cors import CORS
from routes import bp
import models
import db

def create_app(test_config=None):
    app = Flask(__name__)
    CORS(app) # This allows your HTML file to talk to the API
    app.config.from_mapping(
        DATABASE=os.path.join(app.instance_path, 'akb48.db'),
    )

    if test_config is None:
        app.config.from_pyfile('config.py', silent=True)
    else:
        app.config.from_mapping(test_config)

    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    db.init_app(app)
    app.register_blueprint(bp)
    
    with app.app_context():
        models.init_db()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)