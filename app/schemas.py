from marshmallow import fields, validate
from .extensions import ma
from .models import Prompt

class PromptSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Prompt
        load_instance = True
        include_fk = True

    # Validate complexity field in the schema as well
    complexity = fields.Integer(required=True, validate=validate.Range(min=1, max=10))
    title = fields.String(required=True, validate=validate.Length(min=1, max=255))
    content = fields.String(required=True, validate=validate.Length(min=1))

prompt_schema = PromptSchema()
prompts_schema = PromptSchema(many=True)
