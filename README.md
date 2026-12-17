# TezBozor: Product Analytics Module

Analytics module for the TezBozor online grocery store that sorts, filters, transforms, and aggregates product data using `lambda` and built-in functions without `for` or `while` loops.

## Author
* **Name:** Asrorxon Zikriyayev
* **Group:** 101

## Topics Used
* `lambda` expressions (including conditional expressions)
* Built-in functions: `sorted`, `filter`, `map`, `max`, `min`, `sum`

## How to Run
```bash
python main.py
```

## Program Output
```text
=== TezBozor report ===
1. By price: ['Bread', 'Milk', 'Sugar', 'Apple', 'Juice', 'Banana', 'Rice', 'Tea', 'Cheese', 'Honey']
2. Top 3 rated: ['Honey', 'Cheese', 'Tea']
3. In stock: ['Apple', 'Bread', 'Rice', 'Milk', 'Cheese', 'Tea', 'Honey', 'Juice']
4. Drinks: ['Tea', 'Juice']
5. 10% discount: [('Milk', 12600), ('Cheese', 85500)]
6. Most expensive: Honey | Cheapest: Bread
7. Stock value: 5931000 UZS
8. Labels: [('Apple', 'cheap'), ('Banana', 'cheap'), ('Bread', 'cheap'), ('Rice', 'expensive')]
9. Low stock: ['Cheese', 'Honey', 'Juice']
10. Category, then price: ['Bread', 'Milk', 'Cheese', 'Juice', 'Tea', 'Apple', 'Banana', 'Sugar', 'Rice', 'Honey']
```

## Bonus (+10 points)
Added `search(products, text)` in `analytics.py` using `filter` and `lambda` (case-insensitive prefix match on product `name`) and demonstrated it in `main.py`.

```text
Bonus search ('br'): ['Bread']
```