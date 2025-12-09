from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Needed for flash messages

class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price

menu = [
    Coffee("Capachino", 2.5),
    Coffee("Latte", 3.5),
    Coffee("Special", 2.5),
    Coffee("Quali", 2.5),
]

order = []

@app.route('/')
def home():
    total = sum(item.price for item in order)
    return render_template('index.html', menu=menu, order=order, total=total)

@app.route('/add/<int:item_id>')
def add_item(item_id):
    order.append(menu[item_id])
    return redirect(url_for('home'))

@app.route('/clear')
def clear_order():
    order.clear()
    return redirect(url_for('home'))

@app.route('/checkout', methods=['POST'])
def checkout():
    if not order:  # check if the list is empty
        flash("Your order is empty!")
        return redirect(url_for('home'))
    
    total_price = sum(item.price for item in order)  # calculate total
    order.clear()  # clear the order
    flash(f"Order confirmed! Total: ${total_price:.2f}")
    print('new order Here')
    return redirect(url_for('home'))
    

if __name__ == "__main__":
    app.run(debug=True)
