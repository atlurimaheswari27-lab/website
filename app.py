\
from flask import Flask, jsonify, request
import os

app = Flask(__name__)

# Grocery Products
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45},
    {"id": 4, "name": "Tomatoes", "price": 40},
    {"id": 5, "name": "Potatoes", "price": 35}
]

# Cart and Orders
cart = []
orders = []


# Home Page
@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Online Grocery Store</title>
    </head>
    <body>
        <h1>ONLINE GROCERY DELIVERY</h1>
        <h2>Welcome to Grocery Store</h2>
        <p>Python Flask Cloud Application</p>

        <a href="/products">View Products</a><br><br>
        <a href="/cart">View Cart</a><br><br>
        <a href="/orders">View Orders</a>
    </body>
    </html>
    """


# View Products
@app.route("/products", methods=["GET"])
def view_products():
    return jsonify({
        "products": products
    })


# Add Product to Cart
@app.route("/cart/add/<int:product_id>", methods=["POST"])
def add_cart(product_id):

    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({
            "message": "Product not found"
        }), 404

    cart.append(product)

    return jsonify({
        "message": product["name"] + " added to cart",
        "cart": cart
    })


# View Cart
@app.route("/cart", methods=["GET"])
def view_cart():

    total = sum(item["price"] for item in cart)

    return jsonify({
        "cart": cart,
        "total_price": total
    })


# Remove Product from Cart
@app.route("/cart/remove/<int:product_id>", methods=["DELETE"])
def remove_cart(product_id):

    for item in cart:
        if item["id"] == product_id:
            cart.remove(item)

            return jsonify({
                "message": "Product removed from cart",
                "cart": cart
            })

    return jsonify({
        "message": "Product not found in cart"
    }), 404


# Place Order
@app.route("/orders", methods=["POST"])
def place_order():

    if not cart:
        return jsonify({
            "message": "Cart is empty"
        }), 400

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "items": cart.copy(),
        "total": total,
        "status": "Order Confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify(order), 201


# View Orders
@app.route("/orders", methods=["GET"])
def view_orders():
    return jsonify({
        "orders": orders
    })


# Run Application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
