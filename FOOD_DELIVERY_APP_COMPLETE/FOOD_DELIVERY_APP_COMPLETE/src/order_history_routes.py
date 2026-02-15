from flask import Blueprint, session, render_template, redirect, url_for
from dao_impl import OrderDAOImpl

order_history_bp = Blueprint('order_history', __name__)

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
