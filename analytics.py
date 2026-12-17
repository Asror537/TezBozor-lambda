def sort_by_price(products):
    return sorted(products, key=lambda p: p['price'])

def top_rated(products, n=3):
    return sorted(products, key=lambda p: p['price'], reverse=True)[:n]

def in_stock(products):
    return list(filter(lambda p: p['stock'] > 0, products))

def by_category(products, category):
    return list(filter(lambda p: p['category'] == category, products))

def names(products):
    return list(map(lambda p: p['names'], products))

def discounted(products, percent):
    return list(map(lambda p: (p['name'], p['price'] * (100 - percent) // 100.)))