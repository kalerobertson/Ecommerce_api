from flask import Blueprint, request, jsonify
from extensions import db
from models import Product
from schemas import product_schema, products_schema

products_bp = Blueprint("products", __name__)

@products_bp.route("/", methods=["GET"])
def get_products():
    return jsonify(products_schema.dump(products))

@products_bp.route("/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify(product_schema.dump(product))

@products_bp.route("", methods=["POST"])
def create_product():
    data = request.get_json() or {}
    if "name" not in data or "price" not in data:
        return jsonify({"message": "name and price are required"}), 400

    product = Product(name=data["name"], price=data ["price"])
    db.session.add(product)
    db.session.commit()
    return jsonify(product_schema.dump(product)), 201

@products_bp.route("/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    data = request.get_json() or {}
    product.name = data.get("name", product.name)
    product.price = data.get("price", product.price)
    db.session.commit()
    return jsonify(product_schema.dump(product))

@products_bp.route("/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({"message": f"product {product_id} deleted"})
