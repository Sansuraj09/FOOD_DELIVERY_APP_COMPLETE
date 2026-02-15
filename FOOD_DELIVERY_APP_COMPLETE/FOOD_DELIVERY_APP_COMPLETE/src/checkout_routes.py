from flask import Blueprint, request, session, redirect, url_for, render_template
from datetime import datetime
from order import Order
from order_item import OrderItem
from dao_impl import OrderDAOImpl

checkout_bp = Blueprint('checkout', __name__)

@checkout_bp.route('/checkout', methods=['GET', 'POST'])
def checkout():
    """Handle checkout process"""
    
    # Check if user is logged in
    logged_in_user = session.get('loggedInUser')
    if not logged_in_user:
        return redirect(url_for('auth.login'))
    
    if request.method == 'GET':
        # Display checkout page
        return render_template('checkout.html', user=logged_in_user)
    
    elif request.method == 'POST':
        # Process checkout
        cart = session.get('cart')
        
        # Validate cart
        if not cart or not cart.get_items():
            return redirect(url_for('cart.view_cart'))
        
        payment_method = request.form.get('paymentMethod')
        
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
        
        # Prepare order items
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
        return redirect(url_for('cart.view_cart'))
    
    return render_template('order_confirmation.html', order=order, order_items=order_items)
