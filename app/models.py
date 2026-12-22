from datetime import datetime, timezone
from .extensions import db

class Greeting(db.Model):
    __tablename__ = "greetings"
    id = db.Column(db.Integer, primary_key=True)
    public_id = db.Column(db.String(32), unique=True, nullable=False)
    recipient_name = db.Column(db.String(40), nullable=False)
    sender_name = db.Column(db.String(40), nullable=False)
    message = db.Column(db.String(300), nullable=False)
    template_key = db.Column(db.String(30), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        keys = ("public_id", "recipient_name", "sender_name", "message", "template_key")
        return {k: getattr(self, k) for k in keys}
