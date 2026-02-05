from flask import Flask, jsonify, request
from service.models import Product

app = Flask(__name__)

@app.route("/products", methods=["GET"])
def list_products():
    products = Product.all()
    return jsonify([p.name for p in products]), 200
