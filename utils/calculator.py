def calculate_totals(items, gst_rate=5.0, discount_rate=0.0):
    """
    Calculate subtotal, GST, discount, and final total.
    
    items: list of tuples (price, quantity)
    gst_rate: GST percentage (default 5%)
    discount_rate: Discount percentage (default 0%)
    """
    subtotal = sum(price * qty for price, qty in items)

    gst_amount = (subtotal * gst_rate) / 100 if gst_rate > 0 else 0
    discount_amount = (subtotal * discount_rate) / 100 if discount_rate > 0 else 0

    total = subtotal + gst_amount - discount_amount

    return round(subtotal, 2), round(gst_amount, 2), round(discount_amount, 2), round(total, 2)


def format_order_items(order_items):
    """
    Convert order items dict to string for DB storage.
    order_items: dict { 'Item Name': quantity }
    """
    return ", ".join([f"{name} x {qty}" for name, qty in order_items.items()])
