from flask import Blueprint, render_template
from dao_impl import RestaurantDAOImpl

home_bp = Blueprint('home', __name__)

@home_bp.route('/home')
@home_bp.route('/')
def home():
    """Display home page with list of all restaurants"""
    
    restaurant_dao = RestaurantDAOImpl()
    restaurants = restaurant_dao.get_all_restaurants()
    
    return render_template('home.html', restaurant_list=restaurants)
