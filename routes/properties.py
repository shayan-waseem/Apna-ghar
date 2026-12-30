import sqlite3
from flask import Blueprint, render_template, request, redirect, url_for, session, flash, abort
import db
from routes.auth import seller_required

bp = Blueprint("properties", __name__)
TYPES, PURPOSES = ("house", "apartment", "plot"), ("sale", "rent")

@bp.route("/")
def home():
    a, where, values = request.args, ["status = 'approved'"], []
    if a.get("purpose") in PURPOSES:
        where.append("purpose = ?")
        values.append(a["purpose"])
    if a.get("type") in TYPES:
        where.append("type = ?")
        values.append(a["type"])
    if a.get("area"):
        where.append("area LIKE ?")
        values.append(f"%{a['area'].strip()}%")
    for key, op in (("min", ">="), ("max", "<=")):
        n = a.get(key, type=int)
        if n is not None:
            where.append(f"price {op} ?")
            values.append(n)
    for key, column, op in (
        ("beds", "bedrooms", ">="),
        ("min_size", "size_sqyd", ">="),
        ("max_size", "size_sqyd", "<="),
    ):
        n = a.get(key, type=int)
        if n is not None and n >= 0:
            where.append(f"{column} {op} ?")
            values.append(n)
    order = {
        "low": "price",
        "high": "price DESC",
        "size": "size_sqyd DESC",
    }.get(a.get("sort"), "id DESC")
    rows = db.get().execute(
        f"SELECT * FROM properties WHERE {' AND '.join(where)} ORDER BY {order}", values).fetchall()
    areas = db.get().execute(
        "SELECT DISTINCT area FROM properties WHERE status='approved' ORDER BY area").fetchall()
    counts = {
        row["type"]: row["count"]
        for row in db.get().execute(
            "SELECT type, COUNT(*) AS count FROM properties WHERE status='approved' GROUP BY type"
        ).fetchall()
    }
    counts["all"] = sum(counts.values())
    return render_template(
        "index.html", rows=rows, types=TYPES, purposes=PURPOSES,
        areas=[row["area"] for row in areas], counts=counts)

@bp.route("/properties/<int:pid>")
def detail(pid):
    p = db.get().execute("SELECT p.*, u.name AS seller, u.email FROM properties p "
                         "JOIN users u ON u.id = p.seller_id WHERE p.id=? AND p.status='approved'", (pid,)).fetchone()
    if p is None:
        abort(404)
    is_favorite = False
    if session.get("user_id"):
        is_favorite = db.get().execute(
            "SELECT 1 FROM favorites WHERE user_id=? AND property_id=?",
            (session["user_id"], pid)).fetchone() is not None
    related = db.get().execute(
        "SELECT * FROM properties WHERE status='approved' AND id != ? "
        "AND (area = ? OR type = ?) ORDER BY CASE WHEN area = ? THEN 0 ELSE 1 END, id DESC LIMIT 3",
        (pid, p["area"], p["type"], p["area"])).fetchall()
    return render_template("detail.html", p=p, is_favorite=is_favorite, related=related)

@bp.route("/dashboard")
@seller_required
def dashboard():
    rows = db.get().execute(
        "SELECT * FROM properties WHERE seller_id=? ORDER BY id DESC",
        (session["user_id"],)).fetchall()
    inquiries = db.get().execute(
        "SELECT i.*, p.title AS property_title, u.name AS buyer_name, u.email AS buyer_email "
        "FROM inquiries i JOIN properties p ON p.id=i.property_id "
        "JOIN users u ON u.id=i.buyer_id WHERE p.seller_id=? ORDER BY i.created_at DESC",
        (session["user_id"],)).fetchall()
    stats = {
        "listings": len(rows),
        "active": sum(1 for row in rows if row["status"] == "approved"),
        "inquiries": len(inquiries),
    }
    return render_template("dashboard.html", rows=rows, inquiries=inquiries, stats=stats)

@bp.route("/favorites")
def favorites():
    if not session.get("user_id"):
        flash("Log in to view your saved properties.")
        return redirect(url_for("auth.login", next=url_for("properties.favorites")))
    if session.get("role") != "buyer":
        flash("Saved properties are available for buyer accounts.")
        return redirect(url_for("properties.home"))
    rows = db.get().execute(
        "SELECT p.* FROM favorites f JOIN properties p ON p.id=f.property_id "
        "WHERE f.user_id=? AND p.status='approved' ORDER BY f.created_at DESC",
        (session["user_id"],)).fetchall()
    return render_template("favorites.html", rows=rows)

@bp.post("/favorites/<int:pid>/toggle")
def toggle_favorite(pid):
    if not session.get("user_id"):
        flash("Log in to save properties.")
        return redirect(url_for("auth.login", next=url_for("properties.detail", pid=pid)))
    if session.get("role") != "buyer":
        flash("Only buyer accounts can save properties.")
        return redirect(request.referrer or url_for("properties.detail", pid=pid))
    con = db.get()
    if con.execute(
        "SELECT 1 FROM properties WHERE id=? AND status='approved'", (pid,)).fetchone() is None:
        abort(404)
    existing = con.execute(
        "SELECT 1 FROM favorites WHERE user_id=? AND property_id=?",
        (session["user_id"], pid)).fetchone()
    if existing:
        con.execute("DELETE FROM favorites WHERE user_id=? AND property_id=?",
                    (session["user_id"], pid))
        flash("Removed from saved properties.")
    else:
        con.execute("INSERT OR IGNORE INTO favorites(user_id,property_id) VALUES (?,?)",
                    (session["user_id"], pid))
        flash("Saved to your favourites.")
    con.commit()
    return redirect(request.referrer or url_for("properties.detail", pid=pid))

@bp.route("/compare")
def compare():
    try:
        ids = list(dict.fromkeys(
            int(value) for value in request.args.get("ids", "").split(",") if value))[:3]
    except ValueError:
        ids = []
    if not ids:
        return redirect(url_for("properties.home"))
    placeholders = ",".join("?" for _ in ids)
    rows = db.get().execute(
        f"SELECT * FROM properties WHERE id IN ({placeholders}) AND status='approved'",
        ids).fetchall()
    rows_by_id = {p["id"]: p for p in rows}
    ordered_rows = [rows_by_id[pid] for pid in ids if pid in rows_by_id]
    return render_template("compare.html", rows=ordered_rows)

@bp.post("/properties/<int:pid>/inquiry")
def inquiry(pid):
    if not session.get("user_id"):
        flash("Log in to contact the seller.")
        return redirect(url_for("auth.login", next=url_for("properties.detail", pid=pid)))
    if session.get("role") != "buyer":
        flash("Only buyer accounts can send listing inquiries.")
        return redirect(url_for("properties.detail", pid=pid))
    if db.get().execute(
        "SELECT 1 FROM properties WHERE id=? AND status='approved'", (pid,)).fetchone() is None:
        abort(404)
    message = request.form.get("message", "").strip()
    if len(message) < 5:
        flash("Please enter a message of at least 5 characters.")
    else:
        con = db.get()
        con.execute("INSERT INTO inquiries(property_id,buyer_id,message) VALUES (?,?,?)",
                    (pid, session["user_id"], message))
        con.commit()
        flash("Your inquiry has been sent.")
    return redirect(url_for("properties.detail", pid=pid))

@bp.post("/properties/<int:pid>/report")
def report(pid):
    if not session.get("user_id"):
        flash("Log in to report a listing.")
        return redirect(url_for("auth.login", next=url_for("properties.detail", pid=pid)))
    if session.get("role") != "buyer":
        flash("Only buyer accounts can report listings.")
        return redirect(url_for("properties.detail", pid=pid))
    if db.get().execute(
        "SELECT 1 FROM properties WHERE id=? AND status='approved'", (pid,)).fetchone() is None:
        abort(404)
    reason = request.form.get("reason", "").strip()
    if len(reason) < 5:
        flash("Please explain the issue in at least 5 characters.")
    else:
        try:
            con = db.get()
            con.execute("INSERT INTO reports(property_id,user_id,reason) VALUES (?,?,?)",
                        (pid, session["user_id"], reason))
            con.commit()
            flash("The listing was reported. An administrator will review it.")
        except sqlite3.IntegrityError:
            flash("You have already reported this listing.")
    return redirect(url_for("properties.detail", pid=pid))

@bp.route("/properties/add", methods=["GET", "POST"])
@seller_required
def add():
    if request.method == "POST":
        f = request.form
        price, size = f.get("price", 0, type=int), f.get("size_sqyd", 0, type=int)
        title, area = f.get("title", "").strip(), f.get("area", "").strip()
        if (not title or not area or price <= 0 or size <= 0
                or f.get("type") not in TYPES or f.get("purpose") not in PURPOSES):
            flash("Fill in the title and area, with a price and size above zero.")
        else:
            con = db.get()
            cur = con.execute(
                "INSERT INTO properties(seller_id,title,description,purpose,type,area,price,"
                "size_sqyd,bedrooms,bathrooms) VALUES (?,?,?,?,?,?,?,?,?,?)",
                (session["user_id"], title, f.get("description", "").strip(), f["purpose"],
                 f["type"], area, price, size, max(0, f.get("bedrooms", 0, type=int)),
                 max(0, f.get("bathrooms", 0, type=int))))
            con.commit()
            return redirect(url_for("properties.detail", pid=cur.lastrowid))
    areas = db.get().execute(
        "SELECT DISTINCT area FROM properties ORDER BY area").fetchall()
    return render_template(
        "add.html", types=TYPES, purposes=PURPOSES,
        areas=[row["area"] for row in areas])

@bp.route("/properties/<int:pid>/edit", methods=["GET", "POST"])
@seller_required
def edit(pid):
    con = db.get()
    p = con.execute("SELECT * FROM properties WHERE id=? AND seller_id=?",
                    (pid, session["user_id"])).fetchone()
    if p is None:
        abort(404)
    if request.method == "POST":
        f = request.form
        price = f.get("price", 0, type=int)
        size = f.get("size_sqyd", 0, type=int)
        title, area = f.get("title", "").strip(), f.get("area", "").strip()
        if (not title or not area or price <= 0 or size <= 0
                or f.get("type") not in TYPES or f.get("purpose") not in PURPOSES):
            flash("Fill in the title and area, with a price and size above zero.")
        else:
            con.execute(
                "UPDATE properties SET title=?,description=?,purpose=?,type=?,area=?,price=?,"
                "size_sqyd=?,bedrooms=?,bathrooms=? WHERE id=? AND seller_id=?",
                (title, f.get("description", "").strip(), f["purpose"], f["type"], area,
                 price, size, max(0, f.get("bedrooms", 0, type=int)),
                 max(0, f.get("bathrooms", 0, type=int)), pid, session["user_id"]))
            con.commit()
            flash("Property updated.")
            return redirect(url_for("properties.detail", pid=pid))
    areas = con.execute("SELECT DISTINCT area FROM properties ORDER BY area").fetchall()
    return render_template(
        "edit.html", p=p, types=TYPES, purposes=PURPOSES,
        areas=[row["area"] for row in areas])

@bp.post("/properties/<int:pid>/delete")
@seller_required
def delete(pid):
    con = db.get()
    result = con.execute("DELETE FROM properties WHERE id=? AND seller_id=?",
                         (pid, session["user_id"]))
    con.commit()
    if result.rowcount:
        flash("Property deleted.")
    else:
        abort(404)
    return redirect(url_for("properties.dashboard"))
