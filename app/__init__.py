from flask import Flask
from flask_cors import CORS
from redis import Redis
import os
from .config import config_by_name
from .extensions import db, ma

def create_app(config_name='dev'):
    app = Flask(__name__)
    CORS(app)  # Enable CORS for all routes
    app.config.from_object(config_by_name[config_name])

    # Initialize Flask extensions
    db.init_app(app)
    ma.init_app(app)

    with app.app_context():
        from . import models
        db.create_all()

    # Initialize Redis client
    redis_url = app.config.get('REDIS_URL')
    from . import extensions
    try:
        extensions.redis_client = Redis.from_url(redis_url, decode_responses=True)
        extensions.redis_client.ping()
        print("Connected to Redis successfully!")
    except Exception:
        print("Redis not found or connection failed. Using Mock Redis for development.")
        class MockRedis:
            def __init__(self):
                self.data = {}
            def incr(self, key):
                self.data[key] = self.data.get(key, 0) + 1
                return self.data[key]
        extensions.redis_client = MockRedis()

    # Register blueprints
    from .routes import bp as prompts_bp
    app.register_blueprint(prompts_bp)

    return app
