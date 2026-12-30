import os, secrets
from flask import Flask, session, request, abort
import db
from routes.auth import bp as auth_bp
from routes.properties import bp as property_bp

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.teardown_appcontext(db.close)
app.register_blueprint(auth_bp)
app.register_blueprint(property_bp)

def csrf_token():
    session.setdefault("csrf", secrets.token_hex(16))
    return session["csrf"]

@app.before_request
def check_csrf():
    if request.method == "POST" and request.form.get("csrf") != session.get("csrf", ""):
        abort(400)

@app.template_filter("pkr")
def pkr(n):
    if n >= 10_000_000:
        return f"PKR {n / 10_000_000:g} crore"
    if n >= 100_000:
        return f"PKR {n / 100_000:g} lakh"
    return f"PKR {n:,}"

@app.template_filter("property_photo")
def property_photo(pid, property_type="house"):
    photos = {
        1: "photo-1600596542815-ffad4c1539a9",
        2: "photo-1522708323590-d24dbb6b0267",
        3: "photo-1500382017468-9049fed747ef",
        4: "photo-1600585154340-be6161a56a0c",
        5: "photo-1600607687920-4e2a09cf159d",
        6: "photo-1600607687939-ce8a6c25118c",
        7: "photo-1494526585095-c41746248156",
        8: "photo-1500382017468-9049fed747ef",
        9: "photo-1600566753086-00f18fb6b3ea",
        10: "photo-1600047509807-ba8f99d2cdde",
        11: "photo-1493809842364-78817add7ffb",
        12: "photo-1500382017468-9049fed747ef",
        13: "photo-1600607687920-4e2a09cf159d",
        14: "photo-1524758631624-e2822e304c36",
        15: "photo-1600585154340-be6161a56a0c",
    }
    fallback = {
        "house": photos[1],
        "apartment": photos[2],
        "plot": photos[3],
    }.get(property_type, photos[1])
    return photos.get(pid, fallback)

app.jinja_env.globals["csrf_token"] = csrf_token
db.init(app)

if __name__ == "__main__":
    app.run()
