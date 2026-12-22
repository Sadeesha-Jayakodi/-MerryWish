from flask import Blueprint, abort, current_app, render_template
from ..services import find_greeting
from ..validation import TEMPLATES

pages = Blueprint("pages", __name__)

@pages.get("/")
def home():
    return render_template("home.html", templates=TEMPLATES)

@pages.get("/create")
def create():
    return render_template("create.html", templates=TEMPLATES)

@pages.get("/card/<public_id>")
def card(public_id):
    greeting = find_greeting(public_id) or abort(404)
    url = f"{current_app.config['PUBLIC_BASE_URL']}/card/{greeting.public_id}"
    return render_template("card.html", g_=greeting, share_url=url)
