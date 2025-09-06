import os

class Config:
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASS = os.getenv("DB_PASS", "<YOUR PASSWORD>")
    DB_NAME = os.getenv("DB_NAME", "ecommerce_api")
    DB_HOST = os.getenv("DB_HOST", "localhost")

    SQLALCHEMY_DATABASE_URI = "mysql+mysqlconnector://root:Stonie410@localhost/ecommerce"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
