"""
Updated Flask routes with Jinja2 template rendering
Replace the old route files with these implementations
"""

from flask import Blueprint, render_template, request, session, redirect, url_for
from datetime import datetime
from cart import Cart
from cart_item import CartItem
from menu import Menu
from order import Order
from order_item import OrderItem
from password_hashing import PasswordHashing
from user_id_generator import UserIDGenerator
from dao_impl import UserDAOImpl, MenuDAOImpl, OrderDAOImpl, RestaurantDAOImpl

# Create blueprints
home_bp = Blueprint('home', __name__)
auth_bp = Blueprint('auth', __name__)
menu_bp = Blueprint('menu', __name__)
cart_bp = Blueprint('cart', __name__)
checkout_bp = Blueprint('checkout', __name__)
order_history_bp = Blueprint('order_history', __name__)


# ==================== HOME ROUTES ====================
@home_bp.route('/home')
@home_bp.route('/')
def home():
    """Display home page with list of all restaurants"""
    restaurant_dao = RestaurantDAOImpl()
    restaurants = restaurant_dao.get_all_restaurants()
    return render_template('home.html', restaurant_list=restaurants)


# ==================== AUTHENTICATION ROUTES ====================
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user login"""
    if request.method == 'GET':
        return render_template('login.html')
    
    elif request.method == 'POST':
        email = request.form.get('email')
        raw_password = request.form.get('password')
        
        user_dao = UserDAOImpl()
        user = user_dao.get_user_by_email(email)
        
        if user:
            hashed_input_password = PasswordHashing.hash_password(raw_password)
            
            if hashed_input_password == user.get_password():
                # Login successful
                session['loggedInUser'] = user
                session.modified = True
                
                # Check if user has items in cart
                cart = session.get('cart')
                if cart and cart.get_items():
                    return redirect(url_for('checkout.checkout'))
                else:
                    return redirect(url_for('home.home'))
        
        # Login failed
        error_message = "Invalid email or password"
        return render_template('login.html', error_message=error_message), 401


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Handle user registration"""
    # Check if already logged in
    if session.get('loggedInUser'):
        return redirect(url_for('home.home'))
    
    if request.method == 'GET':
        return render_template('register.html')
    
    elif request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        phone = request.form.get('phone')
        raw_password = request.form.get('password')
        
        # Hash password
        hashed_password = PasswordHashing.hash_password(raw_password)
        
        # Create user
        from user import User
        address = phone
        role = "Customer"
        user_id = UserIDGenerator.generate_user_id()
        
        user = User(
            user_id=user_id,
            user_name=username,
            password=hashed_password,
            email=email,
            address=address,
            role=role
        )
        
        # Add to database
        user_dao = UserDAOImpl()
        user_dao.add_user(user)
        
        return redirect(url_for('auth.login'))


@auth_bp.route('/logout')
def logout():
    """Handle user logout"""
    session.clear()
    return redirect(url_for('auth.login'))


# ==================== MENU ROUTES ====================
@menu_bp.route('/menu')
def view_menu():
    """Display menu for a restaurant"""
    restaurant_id = request.args.get('restaurantId')
    
    if not restaurant_id:
        return redirect(url_for('home.home'))
    
    try:
        restaurant_id = int(restaurant_id)
    except ValueError:
        return redirect(url_for('home.home'))
    
    # Store restaurant ID in session
    session['restaurantId'] = restaurant_id
    session.modified = True
    
    # Get menu items
    menu_dao = MenuDAOImpl()
    menu_list = menu_dao.get_all_menu_by_restaurant(restaurant_id)
    
    return render_template('menu.html', menu_list=menu_list)


@menu_bp.route('/cart')
def view_cart():
    """Display shopping cart"""
    cart = session.get('cart')
    return render_template('cart.html', cart=cart)


# ==================== CART ROUTES ====================
@cart_bp.route('/cart', methods=['POST'])
def handle_cart():
    """Handle cart operations: add, update, remove"""
    
    # Initialize cart if doesn't exist
    if 'cart' not in session:
        session['cart'] = Cart()
    
    cart = session['cart']
    
    # Get parameters
    action = request.form.get('action')
    item_id_param = request.form.get('itemId')
    quantity_param = request.form.get('quantity')
    
    # Validate
    if not action or not item_id_param:
        return redirect(url_for('menu.view_cart'))
    
    try:
        item_id = int(item_id_param)
    except ValueError:
        return redirect(url_for('menu.view_cart'))
    
    action = action.lower()
    
    if action == 'add':
        if quantity_param:
            try:
                quantity = int(quantity_param)
                if quantity > 0:
                    add_item_to_cart(cart, item_id, quantity)
            except ValueError:
                pass
    
    elif action == 'update':
        if quantity_param:
            try:
                quantity = int(quantity_param)
                if quantity > 0:
                    cart.update_item(item_id, quantity)
            except ValueError:
                pass
    
    elif action == 'remove':
        cart.remove_item(item_id)
    
    # Update session
    session['cart'] = cart
    session.modified = True
    
    return redirect(url_for('menu.view_cart'))


def add_item_to_cart(cart, item_id, quantity):
    """Helper function to add item to cart"""
    menu_dao = MenuDAOImpl()
    menu_item = menu_dao.get_menu(item_id)
    
    if menu_item:
        item = CartItem(
            item_id=menu_item.get_menu_id(),
            restaurant_id=menu_item.get_restaurant_id(),
            name=menu_item.get_item_name(),
            quantity=quantity,
            price=menu_item.get_price()
        )
        cart.add_item(item)
        
        # Store restaurant ID in session
        session['restaurantId'] = menu_item.get_restaurant_id()
        session.modified = True


# ==================== CHECKOUT ROUTES ====================
@checkout_bp.route('/checkout', methods=['GET', 'POST'])
def checkout():
    """Handle checkout process"""
    
    # Check if user is logged in
    logged_in_user = session.get('loggedInUser')
    if not logged_in_user:
        return redirect(url_for('auth.login'))
    
    if request.method == 'GET':
        return render_template('checkout.html', user=logged_in_user)
    
    elif request.method == 'POST':
        cart = session.get('cart')
        
        # Validate cart
        if not cart or not cart.get_items():
            return redirect(url_for('menu.view_cart'))
        
        payment_method = request.form.get('paymentMethod')
        address = request.form.get('address')
        
        # Create order
        order = Order()
        order.set_user_id(logged_in_user.get_user_id())
        
        # Get restaurant ID from session
        rest_id = session.get('restaurantId')
        if rest_id:
            if isinstance(rest_id, str):
                order.set_restaurant_id(int(rest_id))
            else:
                order.set_restaurant_id(rest_id)
        
        order.set_order_date(datetime.now())
        order.set_payment_method(payment_method)
        order.set_status("Pending")
        
        # Prepare order items and calculate total
        order_items = []
        total_amount = 0
        
        for item_id, cart_item in cart.get_items().items():
            order_item = OrderItem()
            order_item.set_menu_id(cart_item.get_item_id())
            order_item.set_quantity(cart_item.get_quantity())
            item_total = cart_item.get_price() * cart_item.get_quantity()
            order_item.set_item_total(item_total)
            total_amount += item_total
            order_items.append(order_item)
        
        # Add delivery fee
        total_amount += 50
        order.set_total_amount(total_amount)
        
        # Save order to database
        order_dao = OrderDAOImpl()
        order_id = order_dao.add_order(order)
        order_dao.add_order_items(order_id, order_items)
        
        # Clear cart and store order in session
        session.pop('cart', None)
        order.set_order_id(order_id)
        session['order'] = order
        session['orderItems'] = order_items
        session.modified = True
        
        return redirect(url_for('checkout.order_confirmation'))


@checkout_bp.route('/order-confirmation')
def order_confirmation():
    """Display order confirmation page"""
    order = session.get('order')
    order_items = session.get('orderItems')
    
    if not order or not order_items:
        return redirect(url_for('menu.view_cart'))
    
    return render_template('order_confirmation.html', order=order, order_items=order_items)


# ==================== ORDER HISTORY ROUTES ====================
@order_history_bp.route('/viewOrderHistory')
def view_order_history():
    """Display order history for logged-in user"""
    
    logged_in_user = session.get('loggedInUser')
    
    if not logged_in_user:
        return redirect(url_for('auth.login'))
    
    # Get order history
    order_dao = OrderDAOImpl()
    orders = order_dao.get_all_orders_by_user(logged_in_user.get_user_id())
    
    return render_template('vieworderhistory.html', order_history=orders)


# ==================== BLUEPRINT REGISTRATION ====================
# Register blueprints in app.py:
"""
app.register_blueprint(home_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(menu_bp)
app.register_blueprint(cart_bp)
app.register_blueprint(checkout_bp)
app.register_blueprint(order_history_bp)
"""
