from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from redis import Redis

# Initialize extensions
db = SQLAlchemy()
ma = Marshmallow()

# Placeholder for Redis client, will be initialized in app factory
redis_client = None
