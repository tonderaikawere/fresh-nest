from flask import Flask, render_template, url_for, flash, redirect, request, session
from flask_login import login_user, current_user, logout_user, login_required
from extensions import db, bcrypt, login_manager, migrate
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = '5791628bb0b13ce0c676dfde280ba245'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
bcrypt.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'
migrate.init_app(app, db)

from models import User, Product, Category, Order, OrderItem

@app.route("/")
def home():
    products = Product.query.limit(6).all()
    featured_categories = Category.query.limit(8).all()
    return render_template('index.html', products=products, featured_categories=featured_categories)

@app.route("/shop")
def shop():
    search_query = request.args.get('search', '')
    category_id = request.args.get('category_id', type=int)
    page = request.args.get('page', 1, type=int)
    per_page = 12
    
    categories = Category.query.all()
    
    query = Product.query
    if search_query:
        query = query.filter(Product.name.contains(search_query) | Product.description.contains(search_query))
    if category_id:
        query = query.filter_by(category_id=category_id)
        
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    products = pagination.items
    
    return render_template('shop.html', 
                           products=products, 
                           categories=categories, 
                           category_id=category_id, 
                           search_query=search_query,
                           pagination=pagination)

@app.route("/product/<int:product_id>")
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product.html', product=product)

@app.route("/login", methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    # Minimal login logic for now
    if request.method == 'POST':
        email = request.form.get('email')
        user = User.query.filter_by(email=email).first()
        if user and bcrypt.check_password_hash(user.password, request.form.get('password')):
            login_user(user)
            return redirect(url_for('home'))
        else:
            flash('Login Unsuccessful. Please check email and password', 'danger')
    return render_template('auth/login.html')

@app.route("/register", methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        user = User(username=username, email=email, password=hashed_password)
        db.session.add(user)
        db.session.commit()
        flash('Your account has been created! You are now able to log in', 'success')
        return redirect(url_for('login'))
    return render_template('auth/register.html')

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route("/cart")
def cart():
    if 'cart' not in session:
        session['cart'] = {}
    
    cart_items = []
    total = 0
    for product_id, quantity in session['cart'].items():
        product = Product.query.get(int(product_id))
        if product:
            item_total = product.price * quantity
            total += item_total
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'total': item_total
            })
            
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route("/add_to_cart/<int:product_id>", methods=['POST'])
def add_to_cart(product_id):
    if 'cart' not in session:
        session['cart'] = {}
    
    # Simple increment logic
    cart = session['cart']
    qty = int(request.form.get('quantity', 1))
    
    if str(product_id) in cart:
        cart[str(product_id)] += qty
    else:
        cart[str(product_id)] = qty
    
    session['cart'] = cart
    flash('Product added to cart!', 'success')
    return redirect(url_for('cart'))

@app.route("/remove_from_cart/<int:product_id>")
def remove_from_cart(product_id):
    if 'cart' in session:
        cart = session['cart']
        if str(product_id) in cart:
            del cart[str(product_id)]
            session['cart'] = cart
    return redirect(url_for('cart'))

@app.route("/checkout", methods=['GET', 'POST'])
@login_required
def checkout():
    if 'cart' not in session or not session['cart']:
        return redirect(url_for('home'))
        
    cart_items = []
    total = 0
    for product_id, quantity in session['cart'].items():
        product = Product.query.get(int(product_id))
        if product:
            item_total = product.price * quantity
            total += item_total
            cart_items.append({'product': product, 'quantity': quantity, 'total': item_total})

    if request.method == 'POST':
        # Create the order
        order = Order(user_id=current_user.id, total_price=total)
        db.session.add(order)
        db.session.commit()
        
        for item in cart_items:
            order_item = OrderItem(order_id=order.id, product_id=item['product'].id, quantity=item['quantity'], price=item['product'].price)
            db.session.add(order_item)
        
        db.session.commit()
        session['cart'] = {}
        return redirect(url_for('success', order_id=order.id))

    return render_template('checkout.html', cart_items=cart_items, total=total)

@app.route("/success/<int:order_id>")
@login_required
def success(order_id):
    order = Order.query.get_or_404(order_id)
    return render_template('success.html', order=order)

@app.route("/account")
@login_required
def account():
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.date_ordered.desc()).all()
    return render_template('account.html', orders=orders)

@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/contact", methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        flash('Thank you for your message! Our team will get back to you shortly.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')

@app.errorhandler(404)
def error_404(error):
    return render_template('errors/404.html'), 404

@app.errorhandler(500)
def error_500(error):
    return render_template('errors/500.html'), 500

if __name__ == '__main__':
    from waitress import serve
    print("Starting Quantum Marketplace production server on http://127.0.0.1:5000")
    serve(app, host='127.0.0.1', port=5000)
