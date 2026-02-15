from flask import Blueprint, request, session, redirect, url_for, render_template
from dao_impl import UserDAOImpl
from password_hashing import PasswordHashing

auth_bp = Blueprint('auth', __name__)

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


@auth_bp.route('/logout')
def logout():
    """Handle user logout"""
    session.clear()
    return redirect(url_for('auth.login'))


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Handle user registration"""
    
    # Check if user is already logged in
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
        from user_id_generator import UserIDGenerator
        
        address = phone
        role = "customer"
        user_id = UserIDGenerator.generate_user_id()
        
        user = User(
            user_id=user_id,
            user_name=username,
            password=hashed_password,
            email=email,
            address=address,
            role=role
        )
        
        # Add user to database
        user_dao = UserDAOImpl()
        user_dao.add_user(user)
        
        return redirect(url_for('auth.login'))
