from flask import Blueprint, abort, current_app, jsonify, request
from ..extensions import limiter
from ..services import create_greeting, find_greeting
from ..validation import validate

api = Blueprint("api", __name__, url_prefix="/api")

def fail(status, code, message, fields=None):
    error = {"code": code, "message": message, **({"fields": fields} if fields else {})}
    return jsonify(success=False, error=error), status

@api.get("/health")
def health():
    return jsonify(status="ok")

@api.post("/greetings")
@limiter.limit("10 per minute")
def create():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or data.get("website"):  # "website" is the honeypot
        return fail(400, "validation_error", "The request could not be read.")
    clean, errors = validate(data)
    if errors:
        return fail(400, "validation_error", "Please check the highlighted fields.", errors)
    greeting = create_greeting(clean)
    url = f"{current_app.config['PUBLIC_BASE_URL']}/card/{greeting.public_id}"
    return jsonify(success=True, greeting=greeting.to_dict(), share_url=url), 201

@api.get("/greetings/<public_id>")
def read(public_id):
    greeting = find_greeting(public_id) or abort(404)
    return jsonify(success=True, greeting=greeting.to_dict())
