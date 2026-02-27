def add_shipping(cart):
    if cart < 100:
        print(f"Toatal {cart + 10}")
    else:
        print(f"Total: {cart}")
add_shipping(100)