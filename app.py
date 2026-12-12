

from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <h1>Online Shopping Application</h1>
    <h2>Welcome to our store!</h2>
    <p>Product: Shopping Item</p>
    <p>Price: Rs. 500</p>
    <p>Quantity: 2</p>
    <h3>Total Amount: Rs. 1000</h3>
    <h3>Discount: 10%</h3>
    <h2>Final Amount: Rs. 900</h2>
    """)

if __name__ == "__main__":
    app.run()
