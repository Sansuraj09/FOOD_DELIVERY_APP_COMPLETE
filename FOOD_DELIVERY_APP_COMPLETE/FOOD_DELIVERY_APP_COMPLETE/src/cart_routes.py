from flask import Blueprint, request, session, redirect, url_for
from cart import Cart
from cart_item import CartItem
from menu import Menu
from dao_impl import MenuDAOImpl

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/cart', methods=['POST'])
def handle_cart():
    """Handle cart operations: add, update, remove items"""
    # Load cart from session (serialized) or create new
    if 'cart' in session:
        cart = Cart.from_dict(session.get('cart'))
    else:
        cart = Cart()
    
    # Get parameters
    action = request.form.get('action')
    item_id_param = request.form.get('itemId')
    quantity_param = request.form.get('quantity')
    
    # Validate action and itemId
    if not action or not item_id_param:
        return redirect(url_for('menu.view_cart'))
    
    # Parse itemId
    try:
        item_id = int(item_id_param)
    except ValueError:
        return redirect(url_for('menu.view_cart'))
    
    # Handle different actions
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
    session['cart'] = cart.to_dict()
    session.modified = True
    
    return redirect(url_for('menu.view_cart'))


def add_item_to_cart(cart, item_id, quantity):
    """Add item to cart from menu"""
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
        
        # Store restaurant ID in session for "Add More Items" link
        session['restaurantId'] = menu_item.get_restaurant_id()
        session.modified = True
