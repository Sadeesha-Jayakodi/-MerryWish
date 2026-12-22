from flask import render_template, request
from ..extensions import db
from .api import fail

MESSAGES = {404: ("not_found", "We couldn't find that greeting."),
            405: ("method_not_allowed", "That action isn't allowed."),
            413: ("too_large", "That request is too large."),
            429: ("rate_limited", "Too many cards at once. Wait a minute and try again."),
            500: ("server_error", "Something went wrong. Please try again.")}

def register_errors(app):
    def handle(error):
        status = getattr(error, "code", 500)
        if status == 500:
            db.session.rollback()
        code, message = MESSAGES[status]
        if request.path.startswith("/api/"):
            return fail(status, code, message)
        return render_template("error.html", status=status, message=message), status
    for status in MESSAGES:
        app.register_error_handler(status, handle)
