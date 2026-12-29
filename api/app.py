from pathlib import Path

import requests  # noqa: F401  (pinned dependency, kept for the demo)
import yaml
from flask import Flask, jsonify

app = Flask(__name__)
PRODUCTS = Path(__file__).with_name("products.yaml")


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/products")
def products():
    return jsonify(yaml.safe_load(PRODUCTS.read_text()))


if __name__ == "__main__":
    app.run()
