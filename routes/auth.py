import sqlite3
from functools import wraps
from urllib.parse import urlparse
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import db

bp = Blueprint("auth", __name__)

def seller_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if session.get("role") != "seller":
            flash("Log in with a seller account to add a property.")
            return redirect(url_for("auth.login", next=request.path))
        return view(*args, **kwargs)
    return wrapped

def start_session(user_id, name, role):
    session.clear()
    session.update(user_id=user_id, name=name, role=role)

def safe_next_url():
    target = request.form.get("next") or request.args.get("next", "")
    parsed = urlparse(target)
    if target.startswith("/") and not target.startswith("//") and not parsed.netloc:
        return target
    return url_for("properties.home")

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        f = request.form
        name, email = f["name"].strip(), f["email"].strip().lower()
        role = "seller" if f.get("role") == "seller" else "buyer"
        if not name or not email or len(f["password"]) < 8:
            flash("Enter your name, email and a password of 8 or more characters.")
        else:
            try:
                con = db.get()
                cur = con.execute("INSERT INTO users(name,email,password_hash,role) VALUES (?,?,?,?)",
                                  (name, email, generate_password_hash(f["password"]), role))
                con.commit()
                start_session(cur.lastrowid, name, role)
                return redirect(safe_next_url())
            except sqlite3.IntegrityError:
                flash("That email already has an account. Log in instead.")
    return render_template("auth.html", register=True, selected_role=request.args.get("role"))

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = db.get().execute("SELECT * FROM users WHERE email=?",
                                (request.form["email"].strip().lower(),)).fetchone()
        if user and check_password_hash(user["password_hash"], request.form["password"]):
            start_session(user["id"], user["name"], user["role"])
            return redirect(safe_next_url())
        flash("Email or password is incorrect.")
    return render_template("auth.html", register=False)

@bp.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("properties.home"))
