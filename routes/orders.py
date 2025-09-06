from flask import Blueprint, request, jsonify
from datetime import datetime
from extensions import db
from models import Order, Product, User
from schemas import order_schema, orders_schema, products_schema

orders_bp = Blueprint("orders", __name__)

@orders_bp.route("/", methods=["POST"])
def create_order():
    data = request.get_json() or {}
    user_id = data.get("user_id")
    if not user_id:
        return jsonify({"message": "user_id is required"}), 400
    user = User.query.get_or_404(user_id)

    order_date = datetime.utcnow()
    if "order_date" in data:
        try:
            order_date = datetime.fromisoformat(data["order_date"])
        except Exception:
            return jsonify({"message": "Invalid order_date format"}), 400

    order = Order(user_id=user.id, order_date=order_date)
    db.session.add(order)
    db.session.commit()
    return jsonify(order_schema.dump(order)), 201

@orders_bp.route("/<int:order_id>/add_product/<int:product_id>", methods=["PUT"])
def add_product(order_id, product_id):
    order = Order.query.get_or_404(order_id)
    product = Product.query.get_or_404(product_id)
    if product in order.products:
        return jsonify({"message": "product already in order"}), 400
    order.products.append(product)
    db.session.commit()
    return jsonify(order_schema.dump(order))

@orders_bp.route("/<int:order_id>/remove_product/<int:product_id>", methods=["DELETE"])
def remove_product(order_id, product_id):
    order = Order.query.get_or_404(order_id)
    product = Product.query.get_or_404(product_id)
    if product not in order.products:
        return jsonify({"message": "product not in order"}), 404
    order.products.remove(product)
    db.session.commit()
    return jsonify(order_schema.dump(order))

@orders_bp.route("/user/<int:user_id>", methods=["GET"])
def get_orders_for_user(user_id):
    User.query.get_or_404(user_id)
    orders = Order.query.filter_by(user_id=user_id).all()
    return jsonify(orders_schema.dump(orders))

@orders_bp.route("/<int:order_id>/products", methods=["GET"])
def get_products_for_order(order_id):
    order = Order.query.get_or_404(order_id)
    return jsonify(products_schema.dump(order.products))
