from flask import Flask, render_template, request, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from models import db, Dessert, Order

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///desserts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.before_request
def create_tables():
    db.create_all()
    if not Dessert.query.first():
        sample_desserts = [
            Dessert(name="Cake", price=5.99, image="desserts/cake.jpg"),
            Dessert(name="Donut", price=2.99, image="desserts/donut.jpg"),
            Dessert(name="Cupcake", price=3.49, image="desserts/cupcake.jpg")
        ]
        db.session.add_all(sample_desserts)
        db.session.commit()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/menu')
def menu():
    desserts = Dessert.query.all()
    return render_template('menu.html', desserts=desserts)

@app.route('/cart')
def cart():
    orders = Order.query.all()
    total = sum(order.dessert.price * order.quantity for order in orders)
    return render_template('cart.html', orders=orders, total=total)

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    dessert_id = int(request.form['id'])
    quantity = int(request.form['quantity'])
    bundle = request.form['bundle']

    dessert = Dessert.query.get(dessert_id)
    if not dessert:
        return redirect(url_for('menu'))

    existing_order = Order.query.filter_by(dessert_id=dessert_id, bundle=bundle).first()

    if existing_order:
        existing_order.quantity += quantity
    else:
        new_order = Order(dessert_id=dessert_id, bundle=bundle, quantity=quantity)
        db.session.add(new_order)

    db.session.commit()
    return redirect(url_for('cart'))

@app.route('/remove_from_cart/<int:order_id>')
def remove_from_cart(order_id):
    order = Order.query.get(order_id)
    if order:
        db.session.delete(order)
        db.session.commit()
    return redirect(url_for('cart'))

if __name__ == '__main__':
    app.run(debug=True)
