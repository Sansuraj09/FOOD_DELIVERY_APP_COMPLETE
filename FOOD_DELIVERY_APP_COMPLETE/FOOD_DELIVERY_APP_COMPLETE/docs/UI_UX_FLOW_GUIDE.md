# Food Delivery App - Complete UI/UX Flow Guide

## 📱 Application Overview

This document describes the user interface flows based on the provided screenshots and implemented Jinja2 templates.

---

## 🏠 Page 1: Home Page (Landing)

**URL:** `http://localhost:5000/` or `/home`

### Features:
- **Navigation Bar** (Top)
  - Logo: "Food Delivery App" (Orange #fc8019)
  - Links: Home, Login, Sign Up (for non-logged-in users)

- **Restaurant Grid Display**
  - 4 restaurants per row (responsive grid)
  - Each restaurant card shows:
    - Restaurant image (180px height)
    - Restaurant name (bold, dark text)
    - Rating (⭐ with decimal value)
    - Delivery time (30, 25, 35 mins)
    - Cuisine type (Indian, South Indian, Chinese, etc.)
    - Full address
    - "View Menu" button (Orange)

### Restaurants Displayed:
1. Spice Junction - 4.2 ⭐ | Indian | 30 mins
2. The Dosa Corner - 4.0 ⭐ | South Indian | 25 mins
3. Chopstick Express - 4.4 ⭐ | Chinese | 35 mins
4. Namma Biryani - 4.1 ⭐ | Indian | 30 mins
5. Pasta Treats - 4.3 ⭐ | Italian | 40 mins
6. Punjabi Rasoi - 4.5 ⭐ | North Indian | 30 mins
7. Sushi House - 3.9 ⭐ | Japanese | 45 mins
8. Tandoori Nights - 4.2 ⭐ | Mughlai | 35 mins
9. Kerala Kitchen - 4.1 ⭐ | South Indian | 30 mins
10. Urban Andhra - 4.0 ⭐ | Andhra | 25 mins
11. Flavours of Bengal - 3.9 ⭐ | Bengali | 30 mins
12. Delhi Chaat Hub - 4.1 ⭐ | Street Food | 20 mins

### CSS Styling:
- Background: Light beige (#fff8f0)
- Card shadow: Subtle drop shadow
- Hover effect: Cards move up slightly (-5px transform)
- Buttons: Orange background with hover darkening

---

## 📝 Page 2: Sign Up Page

**URL:** `/register`

### Form Fields:
1. **Username** (text input)
   - Placeholder: "Enter your name"
   - Required field

2. **Email** (email input)
   - Placeholder: "Enter your email"
   - Required field

3. **Phone Number** (text input)
   - Placeholder: "Enter your phone number"
   - Required field

4. **Password** (password input)
   - Placeholder: "Create a password"
   - Required field
   - Hidden text display

### Buttons:
- **Sign Up** (Orange button)
  - Full width
  - Font weight: Bold
  - Padding: 12px

### Links:
- "Already have an account? Sign In" (at bottom)
  - "Sign In" is clickable link to login page

### Background:
- Food images blurred/faded in background
- Semi-transparent white form container
- Professional overlay effect

---

## 🔐 Page 3: Sign In Page

**URL:** `/login`

### Form Fields:
1. **Email** (email input)
   - Placeholder: "Enter your email"
   - Required field

2. **Password** (password input)
   - Placeholder: "Enter your password"
   - Required field
   - Hidden text display

### Buttons:
- **Sign In** (Orange button)
  - Full width
  - Font weight: Bold
  - Padding: 12px

### Links:
- "Don't have an account? Sign Up" (at bottom)
  - "Sign Up" is clickable link to registration

### Background:
- Same food imagery as signup page
- Consistent styling across auth pages

---

## 🍽️ Page 4: Menu Page

**URL:** `/menu?restaurantId={id}`

### Header:
- **Page Title:** "🍽️ Explore Our Menu"
- Background: Orange gradient (#fc8019 to #f5a623)
- White text, centered, 32px font

### Menu Items Grid:
- 4 items per row (responsive)
- Each item card displays:
  - **Item Name** (Bold, 18px)
  - **Description** (14px, gray text)
  - **Price** (16px, bold, orange color)
  - **Availability Status** (Green for available, Red for unavailable)
  - **Quantity Input** (Number field, width 60px)
  - **Add Button** (Orange, disabled if unavailable)

### Sample Menu Items:
1. Paneer Butter Masala - ₹180.0 - Available
2. Butter Naan - ₹40.0 - Available
3. Gobi Manchurian - ₹120.0 - Available
4. Jeera Rice - ₹90.0 - Available
5. Ice Cream - ₹256.73 - Available
6. Lassi - ₹33.12 - Available
7. Roomali Roti - ₹232.55 - Available
8. Paneer Tikka - ₹202.12 - Available

### Form Behavior:
- POST to `/cart` with:
  - `itemId`: Menu item ID
  - `quantity`: Selected quantity
  - `action`: "add"

---

## 🛒 Page 5: Shopping Cart Page

**URL:** `/cart`

### Page Title:
- "🛒 Your Cart" (Orange color)

### Cart Items Display:
- Each item shows:
  - **Item Name** (Bold heading)
  - **Price:** ₹180.0
  - **Quantity:** 4
  - **Quantity Input Field** (editable)
  - **Update Button** (Orange)
  - **Remove Button** (Dark red #c0392b)

### Cart Summary Section:
- Background: Light gray (#f9f9f9)
- Displays:
  - **Subtotal:** ₹920.00
  - **Delivery Fee:** ₹50.00
  - **Total:** ₹970.00 (bold, orange, larger font)

### Action Buttons:
1. **"← Add More Items"** (Blue button)
   - Links back to menu page
   - Right-aligned

2. **"Proceed to Checkout →"** (Green button)
   - Links to checkout page
   - Right-aligned

### Empty Cart Message:
- "Your cart is empty"
- "Add some delicious items to get started!"
- Link to browse restaurants

---

## 💳 Page 6: Checkout Page

**URL:** `/checkout`

### Page Title:
- "Confirm Your Order" (Orange color)

### Form Fields:

1. **Delivery Address**
   - Type: Text input
   - Placeholder: "E.g., #12, 2nd Cross, Indiranagar, Bangalore"
   - Pre-populated with user's saved address (if available)
   - Required field

2. **Select Payment Method**
   - Type: Dropdown/Select
   - Options:
     - Cash on Delivery
     - UPI
     - Credit Card
     - Debit Card
   - Default: "-- Choose Payment Method --"
   - Required field

### Button:
- **"Place Order"** (Orange button)
  - Full width
  - Font weight: Bold
  - Padding: 12px

### Form Behavior:
- POST to `/checkout`
- Validates all fields before submission
- Shows error message if validation fails

---

## ✅ Page 7: Order Confirmation Page

**URL:** `/order-confirmation`

### Success Message:
- Large checkmark icon (✓)
- **"Order Placed Successfully!"** (Green color #2ecc71)
- Font size: 28px, bold

### Order Details Box:
- Background: Light gray (#f9f9f9)
- Contains:
  - **Order ID:** #70
  - **Order Date:** (timestamp)
  - **Payment Method:** Cash
  - **Status:** Pending
  - **Total Amount:** ₹920.0 (orange, bold)
  - **Estimated Delivery:** 30–45 minutes

### Ordered Items Table:
- Columns: Item Name, Price, Quantity, Total
- Shows each item with calculations
- Totals row at bottom

### Message:
- "Thank you for ordering from our app!"
- Encourage user to check Order History

### Navigation:
- **"Back to Home"** (Orange button)
  - Links to home page

---

## 📋 Page 8: Order History Page

**URL:** `/viewOrderHistory`

### Page Title:
- "📦 Your Order History" (Orange heading)

### Orders Table:
- Headers: Order ID, Restaurant ID, Order Date, Payment Method, Status, Total Amount
- Columns styled:
  - Orange header background (#fc8019)
  - White text
  - Hover effect on rows (light gray background)

### Status Indicators:
- **Pending:** Yellow background (#fff3cd)
- **Delivered:** Green background (#d4edda)
- **Cancelled:** Red background (#f8d7da)
- **In Progress:** Blue background (#d1ecf1)

### Sample Order Data:
- Order ID: Clickable link (bold)
- Date: Displayed with timestamp
- Payment: Cash, UPI, Credit Card, etc.
- Status: Color-coded badge
- Amount: Formatted as ₹920.00 (orange, bold)

### Empty State:
- "You haven't placed any orders yet."
- "Start ordering your favorite food now!"
- Link to browse restaurants

---

## 👤 Page 9: User Profile/After Login

**URL:** `/home` (when logged in)

### Navigation Changes:
- Instead of "Login | Sign Up"
- Shows: "Welcome, {username}" | Home | View Order History | Logout

### Navigation Links:
1. **Home** - Back to restaurant listing
2. **View Order History** - Shows user's order history
3. **Logout** - Clears session and redirects to login

### Layout:
- Same restaurant grid as unauthenticated home
- All "View Menu" buttons remain functional
- Session maintains cart data

---

## 🔄 User Flow Diagram

```
START
  ↓
HOME PAGE (Restaurants list)
  ↓
  ├─→ Not Logged In?
  │     ├─→ SIGN UP PAGE
  │     │    ↓
  │     │    ✓ Create Account
  │     │    ↓
  │     │    LOGIN PAGE
  │     │
  │     └─→ LOGIN PAGE (if already have account)
  │          ↓
  │          ✓ Authenticate
  │          ↓
  │
  ├─→ MENU PAGE (Select restaurant)
  │    ↓
  │    ├─→ Browse items
  │    ├─→ Select quantity
  │    └─→ ADD TO CART
  │         ↓
  ├─→ SHOPPING CART
  │    ├─→ View items
  │    ├─→ Update quantities
  │    ├─→ Remove items
  │    └─→ PROCEED TO CHECKOUT
  │         ↓
  ├─→ CHECKOUT PAGE
  │    ├─→ Enter delivery address
  │    ├─→ Select payment method
  │    └─→ PLACE ORDER
  │         ↓
  ├─→ ORDER CONFIRMATION
  │    ├─→ Show order details
  │    ├─→ Show items ordered
  │    └─→ Estimated delivery time
  │         ↓
  ├─→ BACK TO HOME
  │    └─→ Can view order history
  │         ↓
  └─→ ORDER HISTORY
       ├─→ View all past orders
       ├─→ See order status
       └─→ View order details
```

---

## 🎨 Color Scheme

| Element | Color | Hex Code |
|---------|-------|----------|
| Primary (Buttons) | Orange | #fc8019 |
| Primary Hover | Dark Orange | #e86f0f |
| Success | Green | #2ecc71 |
| Success Hover | Dark Green | #27ae60 |
| Danger (Remove) | Dark Red | #c0392b |
| Danger Hover | Darker Red | #a93226 |
| Secondary (Add More) | Blue | #3498db |
| Secondary Hover | Dark Blue | #217dbb |
| Background | Light Beige | #fff8f0 |
| Card Background | White | #ffffff |
| Text Primary | Dark Gray | #333333 |
| Text Secondary | Medium Gray | #666666 |
| Border | Light Gray | #cccccc |
| Header | Off-white | #f9f9f9 |

---

## 📐 Responsive Design

### Desktop (1200px+)
- 4 columns for restaurant/menu grid
- Full-width forms
- Desktop navigation

### Tablet (768px - 1199px)
- 2-3 columns for grid
- Adjusted padding/margins
- Touch-friendly button sizes

### Mobile (below 768px)
- 1 column for grid
- Full-width elements
- Stacked layout
- Mobile-optimized forms

---

## 🔐 Session Management

### Before Login:
- Navigation shows: Home, Login, Sign Up
- Cannot access checkout or order history
- Can browse restaurants and menus

### After Login:
- Navigation shows: Welcome {username}, Home, Order History, Logout
- Can add to cart and checkout
- Can view order history
- Session expires after 7 days (configurable)

---

## 📝 Form Validations

### Sign Up Form:
- ✓ Username: Required, non-empty
- ✓ Email: Valid email format
- ✓ Phone: Valid phone number format
- ✓ Password: Required, minimum length

### Login Form:
- ✓ Email: Required, valid format
- ✓ Password: Required, non-empty
- ✓ Server: Validates against hashed password

### Checkout Form:
- ✓ Address: Required, minimum 10 characters
- ✓ Payment Method: Required, valid selection
- ✓ Cart: Must have items
- ✓ User: Must be logged in

---

## 🚀 Quick Navigation

| Page | URL | Authentication |
|------|-----|-----------------|
| Home | `/` or `/home` | ✓ Optional |
| Sign Up | `/register` | ✓ No (redirect if logged in) |
| Login | `/login` | ✓ No (redirect if logged in) |
| Menu | `/menu?restaurantId=X` | ✓ Optional |
| Cart | `/cart` | ✓ Optional |
| Checkout | `/checkout` | ✓ **Required** |
| Confirmation | `/order-confirmation` | ✓ **Required** |
| Order History | `/viewOrderHistory` | ✓ **Required** |
| Logout | `/logout` | ✓ **Required** |

---

## 💡 User Experience Features

### Visual Feedback:
- Button hover effects (color changes, slight elevation)
- Active navigation links highlighted
- Form validation error messages
- Success messages after actions

### Convenience Features:
- Pre-populated address in checkout
- Delivery fee calculated automatically
- Quick "Add More Items" from cart
- One-click logout

### Performance:
- Lazy loading of restaurant images
- Pagination for large result sets
- Session-based state management
- Fast page transitions

---

## 📱 Screenshots Reference

1. **Image 1-2:** Home page with restaurant grid (12 restaurants visible)
2. **Image 3:** Sign Up page with form overlay
3. **Image 4:** Sign In page with form overlay
4. **Image 5:** Menu page with items grid display
5. **Image 6:** Shopping cart with items and totals
6. **Image 7:** Checkout form (address + payment method)
7. **Image 8:** Order confirmation with success message
8. **Image 9:** Home page after login (with user welcome)

---

**This completes the full Food Delivery Application UI/UX Flow!**

All pages are fully functional and connected through Jinja2 templates and Flask routes.
