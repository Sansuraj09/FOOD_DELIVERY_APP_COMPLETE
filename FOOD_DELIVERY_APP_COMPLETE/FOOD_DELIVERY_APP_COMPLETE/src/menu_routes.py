from flask import Blueprint, request, session, render_template, abort
from dao_impl import MenuDAOImpl, RestaurantDAOImpl

menu_bp = Blueprint('menu', __name__)

@menu_bp.route('/menu')
def view_menu():
    """Display menu items for a specific restaurant"""
    
    restaurant_id = request.args.get('restaurantId')
    
    if not restaurant_id:
        abort(400, "Missing restaurant ID")
    
    try:
        restaurant_id = int(restaurant_id)
    except ValueError:
        abort(400, "Invalid restaurant ID")
    
    # Store restaurant ID in session
    session['restaurantId'] = restaurant_id
    session.modified = True
    
    # Get menu items for the restaurant
    menu_dao = MenuDAOImpl()
    menu_list = menu_dao.get_all_menu_by_restaurant(restaurant_id)
    
    # Also fetch restaurant details to show image/name on menu page
    restaurant = RestaurantDAOImpl().get_restaurant(restaurant_id)

    return render_template('menu.html', menu_list=menu_list, restaurant_id=restaurant_id, restaurant=restaurant)


@menu_bp.route('/cart')
def view_cart():
    """Display cart page"""
    # Reconstruct Cart object from session-stored dict for template usage
    from cart import Cart
    if 'cart' in session:
        cart = Cart.from_dict(session.get('cart'))
    else:
        cart = Cart()
    return render_template('cart.html', cart=cart)
