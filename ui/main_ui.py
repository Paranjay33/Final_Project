import streamlit as st
import pandas as pd
from utils import db_utils, calculator, pdf_generator
import os

# Initialize DB
db_utils.init_db()
db_utils.load_menu_from_csv()

def load_menu_df():
    items = db_utils.get_menu_items()
    if items:
        return pd.DataFrame(items, columns=["ID", "Name", "Category", "Price", "GST"])
    else:
        return pd.DataFrame(columns=["ID", "Name", "Category", "Price", "GST"])

def billing_page():
    st.title("🍽 Restaurant Billing System")
    st.subheader("Create New Order")

    menu_df = load_menu_df()
    if menu_df.empty:
        st.warning("Menu is empty! Please add items in Admin Panel.")
        return

    order_type = st.radio("Order Type", ["Dine-In", "Takeaway"])
    
    order_items = {}
    for idx, row in menu_df.iterrows():
        qty = st.number_input(f"{row['Name']} ({row['Price']}₹)", min_value=0, step=1, key=row["ID"])
        if qty > 0:
            order_items[row['Name']] = qty

    gst_rate = st.number_input("GST (%)", min_value=0.0, value=5.0)
    discount_rate = st.number_input("Discount (%)", min_value=0.0, value=0.0)

    if order_items:
        price_qty_pairs = []
        for name, qty in order_items.items():
            price = float(menu_df.loc[menu_df["Name"] == name, "Price"].values[0])
            price_qty_pairs.append((price, qty))

        subtotal, gst_amount, discount_amount, total = calculator.calculate_totals(price_qty_pairs, gst_rate, discount_rate)

        st.markdown(f"**Subtotal:** ₹{subtotal}")
        st.markdown(f"**GST:** ₹{gst_amount}")
        st.markdown(f"**Discount:** ₹{discount_amount}")
        st.markdown(f"**Total:** ₹{total}")

        payment_method = st.selectbox("Payment Method", ["Cash", "Card", "UPI"])

        if st.button("Save Order"):
            # Save order to DB
            items_str = calculator.format_order_items(order_items)
            db_utils.save_order(order_type, items_str, subtotal, gst_amount, discount_amount, total, payment_method)
            st.success("Order saved successfully!")

            # Prepare items list for PDF
            items_list = [
                (name, qty, float(menu_df.loc[menu_df["Name"] == name, "Price"].values[0]))
                for name, qty in order_items.items()
            ]

            # Generate PDF receipt
            os.makedirs("data/receipts", exist_ok=True)
            order_id = len(db_utils.get_sales_report())  # simple ID from row count
            pdf_path = pdf_generator.generate_receipt(
                order_id=order_id,
                order_type=order_type,
                items=items_list,
                subtotal=subtotal,
                gst=gst_amount,
                discount=discount_amount,
                total=total,
                payment_method=payment_method
            )

            # Download button for PDF
            with open(pdf_path, "rb") as f:
                st.download_button("📄 Download Receipt", f, file_name=os.path.basename(pdf_path))

    else:
        st.info("Select at least one item to proceed.")

def admin_page():
    st.title("🔧 Admin Panel")
    st.subheader("Menu Management")

    menu_df = load_menu_df()
    st.dataframe(menu_df)

    st.markdown("### Add New Menu Item")
    name = st.text_input("Item Name")
    category = st.text_input("Category")
    price = st.number_input("Price (₹)", min_value=0.0)
    gst = st.number_input("GST (%)", min_value=0.0, value=5.0)

    if st.button("Add Item"):
        if name and price > 0:
            db_utils.add_menu_item(name, category, price, gst)
            st.success("Item added successfully!")
        else:
            st.error("Enter valid name and price.")

    st.markdown("### Remove Menu Item")
    if not menu_df.empty:
        remove_id = st.selectbox("Select Item ID to Remove", menu_df["ID"])
        if st.button("Remove Item"):
            db_utils.remove_menu_item(remove_id)
            st.success("Item removed successfully!")

def reports_page():
    st.title("📊 Sales Reports")
    sales = db_utils.get_sales_report()
    if sales:
        df = pd.DataFrame(sales, columns=["ID", "Order Type", "Items", "Subtotal", "GST", "Discount", "Total", "Payment Method", "Timestamp"])
        st.dataframe(df)
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Download CSV", csv, "sales_report.csv", "text/csv")
    else:
        st.info("No sales data available.")

def run_ui():
    menu = st.sidebar.radio("Navigation", ["Billing", "Admin", "Reports"])
    if menu == "Billing":
        billing_page()
    elif menu == "Admin":
        admin_page()
    elif menu == "Reports":
        reports_page()
