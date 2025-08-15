from fpdf import FPDF
from datetime import datetime
import os

def generate_receipt(order_id, order_type, items, subtotal, gst, discount, total, payment_method):
    pdf = FPDF()
    pdf.add_page()

    # Title
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "Restaurant Bill", ln=True, align="C")

    # Order Details
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 8, f"Order ID: {order_id}", ln=True)
    pdf.cell(0, 8, f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
    pdf.cell(0, 8, f"Order Type: {order_type}", ln=True)
    pdf.cell(0, 8, f"Payment Method: {payment_method}", ln=True)
    pdf.ln(5)

    # Table Header
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(80, 8, "Item", border=1)
    pdf.cell(30, 8, "Qty", border=1)
    pdf.cell(40, 8, "Price", border=1)
    pdf.cell(40, 8, "Total", border=1)
    pdf.ln()

    # Table Rows
    pdf.set_font("Arial", '', 12)
    for item, qty, price in items:
        pdf.cell(80, 8, item, border=1)
        pdf.cell(30, 8, str(qty), border=1)
        pdf.cell(40, 8, f"Rs{price:.2f}", border=1)
        pdf.cell(40, 8, f"Rs{price * qty:.2f}", border=1)
        pdf.ln()

    # Summary
    pdf.ln(5)
    pdf.cell(0, 8, f"Subtotal: Rs{subtotal:.2f}", ln=True)
    pdf.cell(0, 8, f"GST: Rs{gst:.2f}", ln=True)
    pdf.cell(0, 8, f"Discount: Rs{discount:.2f}", ln=True)
    pdf.cell(0, 8, f"Total: Rs{total:.2f}", ln=True)

    # Save PDF
    folder = "data/receipts"
    os.makedirs(folder, exist_ok=True)
    file_path = os.path.join(folder, f"receipt_{order_id}.pdf")
    pdf.output(file_path)

    return file_path
