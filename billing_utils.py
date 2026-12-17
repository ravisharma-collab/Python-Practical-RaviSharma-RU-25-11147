# Name: Ravi SHarma
# Roll Number: RU-25-11147
# Unit: Unit 2
# Question Number: 2.1 helper

import math
from datetime import datetime


def compute_bill(cart, promo_cats, gst_rate=0.18):
    subtotal = sum(item["price"] * item["qty"] for item in cart)
    cats = {item["category"] for item in cart}
    promo_hit = cats & promo_cats
    rate = 0.15 if subtotal >= 2000 else 0.10 if subtotal >= 1000 else 0.05 if subtotal >= 500 else 0.0
    discount = round(subtotal * rate, 2)
    gst = round((subtotal - discount) * gst_rate, 2)
    total = math.ceil(subtotal - discount + gst)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return subtotal, discount, gst, total, cats, promo_hit, stamp
