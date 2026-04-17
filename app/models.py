import uuid
from datetime import datetime, timezone
from sqlalchemy.orm import validates
from .extensions import db

class Prompt(db.Model):
    __tablename__ = 'prompts'

    # Using string representation of UUID for id
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, nullable=False)
    complexity = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    @validates('complexity')
    def validate_complexity(self, key, complexity):
        if not isinstance(complexity, int):
            raise ValueError("Complexity must be an integer.")
        if complexity < 1 or complexity > 10:
            raise ValueError("Complexity must be between 1 and 10.")
        return complexity

    def __repr__(self):
        return f"<Prompt {self.title}>"
