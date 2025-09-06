from flask import Flask, jsonify
from config import Config
from extensions import db, ma
from routes.users import users_bp
from routes.products import products_bp
from routes.orders import orders_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    ma.init_app(app)

    # Register blueprints
    from routes.users import users_bp
    from routes.products import products_bp
    from routes.orders import orders_bp

    app.register_blueprint(users_bp, url_prefix="/users")
    app.register_blueprint(products_bp, url_prefix="/products")
    app.register_blueprint(orders_bp, url_prefix="/orders")

    # ✅ Create tables at startup
    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
