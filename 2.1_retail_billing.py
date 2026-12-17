# Name: Ravi Sharma
# Roll Number: RU-25-11147
# Unit: Unit 2
# Question Number: 2.1

from billing_utils import compute_bill

inventory = {
    "P1": {"name": "Mouse", "category": "Tech", "price": 600.0, "stock": 10},
    "P2": {"name": "Pen", "category": "Stationery", "price": 100.0, "stock": 30},
    "P3": {"name": "Kettle", "category": "Home", "price": 950.0, "stock": 8},
}
promo_categories = {"Tech", "Home"}
cart = []

while True:
    print("\n1. Inventory  2. Add to Cart  3. Invoice  4. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        for k, v in inventory.items():
            print(k, v)
    elif ch == "2":
        code = input("Item code: ").strip().upper()
        try:
            qty = int(input("Quantity: "))
        except ValueError:
            print("Invalid quantity.")
            continue
        if code in inventory and 0 < qty <= inventory[code]["stock"]:
            inventory[code]["stock"] -= qty
            item = inventory[code]
            cart.append({"name": item["name"], "category": item["category"], "price": item["price"], "qty": qty})
            print("Added.")
        else:
            print("Check item code or stock.")
    elif ch == "3":
        if not cart:
            print("Cart empty.")
            continue
        sub, disc, gst, total, cats, hit, stamp = compute_bill(cart, promo_categories)
        print(f"[{stamp}] Subtotal: {sub:.2f} | Disc: -{disc:.2f} | GST: +{gst:.2f} | Total: {total:.2f}")
        print("Categories:", cats, "| Promo hit:", hit)
    elif ch == "4":
        break
