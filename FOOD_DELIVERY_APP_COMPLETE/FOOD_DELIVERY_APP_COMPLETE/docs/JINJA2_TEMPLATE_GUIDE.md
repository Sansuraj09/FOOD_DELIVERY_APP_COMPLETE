# Jinja2 Template Guide for Food Delivery Application

## Overview

All JSP files have been converted to **Jinja2 HTML templates** for Flask. Jinja2 is a modern templating language similar to JSP but optimized for Python/Flask.

---

## 📁 Template File Structure

```
templates/
├── base.html                    # Base template (included in all pages)
├── home.html                    # Home page with restaurants
├── login.html                   # Login page
├── register.html                # Registration page
├── menu.html                    # Menu items for restaurant
├── cart.html                    # Shopping cart
├── checkout.html                # Checkout form
├── order_confirmation.html      # Order confirmation
└── vieworderhistory.html        # Order history
```

---

## 🔄 JSP to Jinja2 Conversion Mapping

### Control Structures

**JSP:**
```jsp
<% if (condition) { %>
    <p>True</p>
<% } else { %>
    <p>False</p>
<% } %>
```

**Jinja2:**
```jinja
{% if condition %}
    <p>True</p>
{% else %}
    <p>False</p>
{% endif %}
```

### Variable Output

**JSP:**
```jsp
<%= variable %>
<%= object.getMethod() %>
```

**Jinja2:**
```jinja
{{ variable }}
{{ object.get_method() }}
```

### Loops

**JSP:**
```jsp
<% for (Item item : items) { %>
    <p><%= item.getName() %></p>
<% } %>
```

**Jinja2:**
```jinja
{% for item in items %}
    <p>{{ item.get_name() }}</p>
{% endfor %}
```

### Session/Request Data

**JSP:**
```jsp
<% User user = (User) session.getAttribute("loggedInUser"); %>
<%= user.getUserName() %>
```

**Jinja2:**
```jinja
{{ session.get('loggedInUser').get_user_name() }}
```

---

## 📝 Template Files Details

### 1. **base.html** - Base Template
The parent template that all pages inherit from. Includes:
- Navigation bar with login/logout
- Footer
- Common CSS styles
- `{% block content %}` where page-specific content goes

**Usage:**
```jinja
{% extends "base.html" %}

{% block title %}Page Title{% endblock %}

{% block content %}
    <!-- Page-specific content -->
{% endblock %}
```

### 2. **home.html** - Home Page
Displays list of restaurants with:
- Restaurant cards with images
- Rating, delivery time, cuisine type
- "View Menu" button

**Variables passed from Flask:**
```python
restaurant_list = [Restaurant objects...]
```

### 3. **login.html** - Login Page
Form for user login with:
- Email input
- Password input
- Sign In button
- Link to registration

**Error display:**
```jinja
{% if error_message %}
    <div class="error">{{ error_message }}</div>
{% endif %}
```

### 4. **register.html** - Registration Page
Form for new user registration with:
- Username input
- Email input
- Phone number input
- Password input
- Sign Up button

### 5. **menu.html** - Menu Page
Displays menu items for selected restaurant:
- Item name, description, price
- Availability status
- Quantity input
- "Add to Cart" button

**Variables:**
```python
menu_list = [Menu objects...]
```

### 6. **cart.html** - Shopping Cart
Shows items in cart with:
- Item details and prices
- Quantity update field
- Remove button
- Cart summary with total
- Checkout button

**Variables:**
```python
cart = Cart object
session['restaurantId'] = restaurant ID
```

### 7. **checkout.html** - Checkout Page
Payment and delivery form with:
- Delivery address input
- Payment method dropdown
- Place Order button

### 8. **order_confirmation.html** - Order Confirmation
Shows confirmation after order placement with:
- Order ID
- Order details (date, payment, total)
- List of ordered items
- Estimated delivery time

### 9. **vieworderhistory.html** - Order History
Displays user's past orders in a table with:
- Order ID
- Order date
- Payment method
- Status
- Total amount

---

## 🔗 Template Tag Reference

### Inheritance
```jinja
{% extends "base.html" %}        # Inherit from base template
{% block content %}...{% endblock %}  # Define block content
```

### Control Flow
```jinja
{% if condition %}
{% elif condition %}
{% else %}
{% endif %}

{% for item in items %}
{% endfor %}

{% for item in items %}
    {% if loop.first %}First item{% endif %}
    {% if loop.last %}Last item{% endif %}
    {% if loop.index0 == 0 %}First{% endif %}
{% endfor %}
```

### Filters
```jinja
{{ string|upper }}              # Convert to uppercase
{{ string|lower }}              # Convert to lowercase
{{ number|round(2) }}           # Round to 2 decimals
{{ "%.2f"|format(price) }}      # Format as currency
{{ items|length }}              # Get list length
{{ items|first }}               # Get first item
{{ items|last }}                # Get last item
```

### URL Building
```jinja
{{ url_for('route_name') }}
{{ url_for('route_name', param=value) }}
{{ url_for('home.home') }}
{{ url_for('menu.view_menu', restaurantId=123) }}
```

### Session/Request
```jinja
{{ session.get('loggedInUser') }}
{{ request.form.get('email') }}
{{ request.args.get('restaurantId') }}
```

---

## 🎨 Common Patterns

### Conditional Rendering

**Show content only if user is logged in:**
```jinja
{% if session.get('loggedInUser') %}
    <p>Welcome, {{ session['loggedInUser'].get_user_name() }}</p>
    <a href="{{ url_for('auth.logout') }}">Logout</a>
{% else %}
    <a href="{{ url_for('auth.login') }}">Login</a>
{% endif %}
```

### Loop with Index

**Loop through items with index:**
```jinja
{% for item in items %}
    <tr>
        <td>{{ loop.index }}</td>
        <td>{{ item.get_name() }}</td>
    </tr>
{% endfor %}
```

### Empty List Check

**Show message if list is empty:**
```jinja
{% if items and items|length > 0 %}
    <ul>
    {% for item in items %}
        <li>{{ item }}</li>
    {% endfor %}
    </ul>
{% else %}
    <p>No items found</p>
{% endif %}
```

### Form Handling

**Submit form data:**
```jinja
<form action="{{ url_for('cart.handle_cart') }}" method="post">
    <input type="hidden" name="itemId" value="{{ menu.get_menu_id() }}">
    <input type="number" name="quantity" value="1">
    <input type="hidden" name="action" value="add">
    <button type="submit">Add to Cart</button>
</form>
```

### Formatting Values

**Format price with 2 decimals:**
```jinja
₹{{ "%.2f"|format(price) }}
```

**Format date:**
```jinja
{{ order.get_order_date().strftime('%Y-%m-%d %H:%M') }}
```

---

## 🚀 How Templates Connect to Python

### Route Handler (Python)
```python
@app.route('/menu')
def view_menu():
    menu_list = menu_dao.get_all_menu_by_restaurant(restaurant_id)
    return render_template('menu.html', menu_list=menu_list)
```

### Template (Jinja2)
```jinja
{% for menu in menu_list %}
    <h3>{{ menu.get_item_name() }}</h3>
    <p>{{ menu.get_description() }}</p>
{% endfor %}
```

### Flow
1. Route handler executes Python code
2. Fetches data from database (DAO)
3. Passes data to `render_template()`
4. Jinja2 processes template with data
5. Returns HTML to browser

---

## 📌 Template Best Practices

### 1. Use Template Inheritance
```jinja
{% extends "base.html" %}  # Always extend base
```

### 2. Safe Variable Access
```jinja
{{ object.method() or 'Default Value' }}
{{ session.get('key') }}           # Won't throw error if missing
```

### 3. Filter for Formatting
```jinja
{{ "%.2f"|format(price) }}         # Format prices
{{ date|strftime('%Y-%m-%d') }}    # Format dates
```

### 4. URL Building
```jinja
href="{{ url_for('auth.login') }}"  # Always use url_for()
```

### 5. Comments
```jinja
{# This is a comment #}
{# Comment the template, not the HTML #}
```

---

## 🔐 Security Features

### Auto-Escaping
Jinja2 automatically escapes HTML to prevent XSS attacks:
```jinja
{{ user_input }}  # Safely escaped
{{ user_input|safe }}  # Only use if you trust the content
```

### CSRF Protection (when using Flask-WTF)
```jinja
<form method="post">
    {{ csrf_token() }}  # Add this to forms
    ...
</form>
```

---

## 🧪 Testing Templates

### Test rendering locally:
```python
from flask import render_template_string

template_string = """
{% if user %}
    Hello {{ user.name }}!
{% endif %}
"""

result = render_template_string(template_string, user=user)
print(result)
```

---

## 📚 Quick Reference

| JSP | Jinja2 |
|-----|--------|
| `<%= expr %>` | `{{ expr }}` |
| `<% code %>` | `{% code %}` |
| `getMethod()` | `get_method()` |
| `session.getAttribute()` | `session.get()` |
| `request.getParameter()` | `request.form.get()` |
| `for (x : list)` | `for x in list` |
| `if (cond) { }` | `if cond ... endif` |

---

## 🔧 Setup Instructions

### 1. Create templates directory
```bash
mkdir templates
```

### 2. Copy all HTML files to templates/
```bash
cp *.html templates/
```

### 3. Update app.py
```python
from flask import Flask, render_template

app = Flask(__name__, template_folder='templates')

# Register blueprints with templates
from routes_with_templates import home_bp, auth_bp, menu_bp
app.register_blueprint(home_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(menu_bp)
```

### 4. Run application
```bash
python app.py
```

---

## 📖 Additional Resources

- Jinja2 Documentation: https://jinja.palletsprojects.com/
- Flask Template Tutorial: https://flask.palletsprojects.com/templates/
- Jinja2 vs JSP: https://jinja.palletsprojects.com/faq/#jinja-vs-jsp

---

**All templates are fully functional and ready to use with Flask!** ✓
