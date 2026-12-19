
from flask import Flask, render_template, redirect, url_for, session, request
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "ecommerce_project_secret"

# Product Catalogue
products = [
    {"id": 1, "name": "Laptop", "price": 45000, "category": "Electronics"},
    {"id": 2, "name": "Headphones", "price": 1500, "category": "Electronics"},
    {"id": 3, "name": "Mobile Phone", "price": 15000, "category": "Electronics"},
    {"id": 4, "name": "Smart Watch", "price": 2500, "category": "Electronics"},
    {"id": 5, "name": "Running Shoes", "price": 1999, "category": "Fashion"},
    {"id": 6, "name": "T-Shirt", "price": 799, "category": "Fashion"},
    {"id": 7, "name": "Wrist Watch", "price": 1200, "category": "Fashion"},
    {"id": 8, "name": "Smart Lamp", "price": 999, "category": "Home"},
    {"id": 9, "name": "Office Chair", "price": 5500, "category": "Home"}
]

# Demo User
users = {
    "anupam8091@gmail.com": {
        "name": "Anupam",
        "password": generate_password_hash("anu@123")
    }
}


# Home Page
@app.route("/")
def home():
    selected_category = request.args.get("category", "")

    if selected_category:
        filtered_products = [
            p for p in products
            if p["category"].lower() == selected_category.lower()
        ]
    else:
        filtered_products = products

    return render_template(
        "index.html",
        products=filtered_products,
        logged_in="user" in session,
        message=session.pop("message", ""),
        search_query="",
        search_done=False,
        selected_category=selected_category
    )


# Registration
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or not password:
            return render_template(
                "register.html",
                message="All fields are required!"
            )

        if password != confirm_password:
            return render_template(
                "register.html",
                message="Passwords do not match!"
            )

        if email in users:
            return render_template(
                "register.html",
                message="Email already registered!"
            )

        users[email] = {
            "name": name,
            "password": generate_password_hash(password)
        }

        return render_template(
            "register.html",
            message="Registration successful!"
        )

    return render_template("register.html")


# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = users.get(email)

        if user and check_password_hash(user["password"], password):
            session["user"] = email
            return redirect(url_for("home"))

        return render_template(
            "login.html",
            message="Invalid email or password!"
        )

    return render_template("login.html")


# Logout
@app.route("/logout")
def logout():
    session.pop("user", None)
    session["message"] = "You have been logged out successfully!"
    return redirect(url_for("home"))


# Product Details
@app.route("/product/<int:product_id>")
def product_detail(product_id):
    product = next(
        (p for p in products if p["id"] == product_id), None
    )

    if product is None:
        return "Product not found!", 404

    return render_template(
        "product_detail.html",
        product=product,
        logged_in="user" in session
    )

# Product Search
@app.route("/search", methods=["GET"])
def search():
    search_query = request.args.get("q", "").strip()

    filtered_products = [
        product for product in products
        if search_query.lower() in product["name"].lower()
    ] if search_query else []

    return render_template(
        "index.html",
        products=filtered_products,
        logged_in="user" in session,
        message=session.pop("message", ""),
        search_query=search_query,
        search_done=True,
        selected_category=""
    )



# Shopping Cart
@app.route("/cart")
def cart():
    cart_items = session.get("cart", [])

    grouped_items = {}

    for item in cart_items:
        product_id = item["id"]

        if product_id not in grouped_items:
            grouped_items[product_id] = {
                "id": item["id"],
                "name": item["name"],
                "price": item["price"],
                "quantity": 0
            }

        grouped_items[product_id]["quantity"] += 1

    cart_items = list(grouped_items.values())

    total = sum(
        item["price"] * item["quantity"]
        for item in cart_items
    )

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )


# Add to Cart
@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    product = next(
        (p for p in products if p["id"] == product_id), None
    )

    if product:
        cart_items = session.get("cart", [])
        cart_items.append(product)
        session["cart"] = cart_items

    return redirect(url_for("cart"))


# Update Cart Quantity
@app.route("/update_cart/<int:product_id>", methods=["POST"])
def update_cart(product_id):
    cart_items = session.get("cart", [])

    try:
        quantity = int(request.form.get("quantity", 1))
    except (ValueError, TypeError):
        quantity = 1

    quantity = max(1, min(quantity, 10))

    product = next(
        (p for p in products if p["id"] == product_id), None
    )

    if product:
        cart_items = [
            item for item in cart_items
            if item["id"] != product_id
        ]

        for _ in range(quantity):
            cart_items.append(product)

    session["cart"] = cart_items

    return redirect(url_for("cart"))


# Remove Product from Cart
@app.route("/remove_from_cart/<int:product_id>")
def remove_from_cart(product_id):
    cart_items = session.get("cart", [])

    cart_items = [
        item for item in cart_items
        if item["id"] != product_id
    ]

    session["cart"] = cart_items

    return redirect(url_for("cart"))



# Checkout
@app.route("/checkout")
def checkout():
    cart_items = session.get("cart", [])

    if not cart_items:
        return redirect(url_for("cart"))

    grouped_items = {}

    for item in cart_items:
        product_id = item["id"]

        if product_id not in grouped_items:
            grouped_items[product_id] = {
                "id": item["id"],
                "name": item["name"],
                "price": item["price"],
                "quantity": 0
            }

        grouped_items[product_id]["quantity"] += 1

    cart_items = list(grouped_items.values())

    total = sum(
        item["price"] * item["quantity"]
        for item in cart_items
    )

    return render_template(
        "checkout.html",
        cart_items=cart_items,
        total=total
    )



# Place Order
@app.route("/place_order", methods=["POST"])
def place_order():
    cart_items = session.get("cart", [])

    if not cart_items:
        return redirect(url_for("cart"))

    customer = {
        "name": request.form.get("name"),
        "email": request.form.get("email"),
        "phone": request.form.get("phone"),
        "address": request.form.get("address"),
        "payment": request.form.get("payment")
    }

    if not all(customer.values()):
        return "Please complete all checkout fields.", 400

    total = sum(
    item["price"] * item.get("quantity", 1)
    for item in cart_items
)

    session["cart"] = []

    return render_template(
        "order_success.html",
        
        customer=customer,
        total=total
    )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)