def halve_prices(cart):
   for price in cart:
      print(f"New price: {price/2}")
cart_list = [5, 20, 8]
halve_prices(cart_list)