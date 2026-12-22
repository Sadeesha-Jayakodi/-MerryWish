import secrets
from .extensions import db
from .models import Greeting

def create_greeting(data):
    greeting = Greeting(public_id=secrets.token_urlsafe(16), **data)
    db.session.add(greeting)
    db.session.commit()
    return greeting

def find_greeting(public_id):
    return db.session.execute(db.select(Greeting).filter_by(public_id=public_id)).scalar_one_or_none()
