import os
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Demo-only configuration. Do not use this pattern in production.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "demo-only-change-me")
app.config["SESSION_COOKIE_HTTPONLY"] = True
# Intentionally omitted for this training app: Secure/SameSite cookie settings
# and HTTP security headers. ZAP Baseline may report missing headers.


PRODUCTS = [
    {"id": 1, "name": "Notebook", "price": 4.50, "description": "A simple paper notebook."},
    {"id": 2, "name": "Desk Lamp", "price": 19.99, "description": "A small LED desk lamp."},
    {"id": 3, "name": "Water Bottle", "price": 12.00, "description": "A reusable bottle."},
]


@app.after_request
def add_demo_headers(response):
    # Deliberately minimal so passive DAST has some configuration to inspect.
    response.headers["X-Demo-App"] = "Security Pipeline Demo"
    return response


@app.get("/")
def index():
    return render_template("index.html", products=PRODUCTS)


@app.get("/health")
def health():
    return jsonify({"status": "ok", "app": "security-pipeline-demo"})


@app.get("/api/products")
def products():
    return jsonify(PRODUCTS)


@app.get("/search")
def search():
    # Flask/Jinja auto-escapes the query when rendered in the template.
    query = request.args.get("q", "").strip().lower()
    results = [p for p in PRODUCTS if query in p["name"].lower()]
    return render_template("search.html", query=query, products=results)


@app.post("/feedback")
def feedback():
    # Demo-only: accepts a message but does not persist or send it anywhere.
    message = request.form.get("message", "").strip()
    return render_template("feedback.html", submitted=bool(message))


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # Debug mode is intentionally enabled only as a scanner-training example.
    # Never enable Flask debug mode on an exposed production service.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=True)
