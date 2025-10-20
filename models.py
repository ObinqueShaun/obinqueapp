from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Dessert(db.Model):
    table_name = 'desserts'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    image = db.Column(db.String(200), nullable=False)

class Order(db.Model):
    table_name = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('desserts.id'))
    bundle = db.Column(db.String(50), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)

    dessert = db.relationship('Dessert', backref='orders')