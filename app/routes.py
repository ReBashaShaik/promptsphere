from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from . import extensions
from .models import Prompt
from .schemas import prompt_schema, prompts_schema

bp = Blueprint('prompts', __name__, url_prefix='/prompts')

@bp.route('/', methods=['GET'])
def get_prompts():
    prompts = Prompt.query.all()
    result = prompts_schema.dump(prompts)
    return jsonify(result), 200

@bp.route('/', methods=['POST'])
def create_prompt():
    json_data = request.get_json()
    if not json_data:
        return jsonify({"error": "No input data provided"}), 400

    try:
        # Validate and deserialize input
        new_prompt = prompt_schema.load(json_data, session=extensions.db.session)
    except ValidationError as err:
        return jsonify(err.messages), 400

    extensions.db.session.add(new_prompt)
    extensions.db.session.commit()

    return jsonify(prompt_schema.dump(new_prompt)), 201

@bp.route('/<string:id>/', methods=['GET'])
def get_prompt(id):
    prompt = Prompt.query.get_or_404(id)
    
    # Increment view counter in Redis
    redis_key = f"prompt:{id}:views"
    try:
        # Increment returns the new value
        view_count = extensions.redis_client.incr(redis_key)
    except Exception as e:
        # Fallback if Redis is down
        print(f"Redis error: {e}")
        view_count = 0

    # Serialize prompt and attach view_count
    result = prompt_schema.dump(prompt)
    result['view_count'] = view_count
    
    return jsonify(result), 200
