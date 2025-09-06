from flask import Blueprint, request, jsonify
from extensions import db
from models import User
from schemas import user_schema, users_schema

users_bp = Blueprint("users", __name__)

@users_bp.route("/", methods=["GET"])
def get_users():
    users = User.query.all()
    return jsonify(users_schema.dump(users))

@users_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user_schema.dump(user))

@users_bp.route("/", methods=["POST"])
def create_user():
    data = request.get_json() or {}
    if "name" not in data or "email" not in data:
        return jsonify({"message": "name and email are required"}), 400
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"message": "email already exists"}), 400

    user = User(name=data["name"], address=data.get("address", ""), email=data["email"])
    db.session.add(user)
    db.session.commit()
    return jsonify(user_schema.dump(user)), 201

@users_bp.route("/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json() or {}
    if "email" in data and data["email"] != user.email:
        if User.query.filter_by(email=data["email"]).first():
            return jsonify({"message": "email already exists"}), 400
        user.email = data["email"]

    user.name = data.get("name", user.name)
    user.address = data.get("address", user.address)
    db.session.commit()
    return jsonify(user_schema.dump(user))

@users_bp.route("/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": f"user {user_id} deleted"})
