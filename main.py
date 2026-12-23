"""A small Flask app: a page, a JSON route and a health check.

On Dmaap it is served by gunicorn (see Procfile). On your computer,
`flask --app main run --debug` starts the development server.
"""

from datetime import datetime, timezone

from flask import Flask, jsonify, render_template

app = Flask(__name__)


@app.get("/")
def home():
    rendered_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return render_template("index.html", rendered_at=rendered_at)


@app.get("/api/hello")
def hello():
    return jsonify(message="Hello from Flask on Dmaap")


@app.get("/health")
def health():
    # Dmaap sends visitors to a new version only after this answers with a status below 400.
    return jsonify(status="ok")
