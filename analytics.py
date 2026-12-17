def sort_by_price(products):
    return sorted(products, key=lambda p: p['price'])

def top_rated(products, n=3):
    return sorted(products, key=lambda p: p['price'], reverse=True)[:n]

def in_stock(products):
    return list(filter(lambda p: p['stock'] > 0, products))