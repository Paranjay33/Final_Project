# 🍽 Restaurant Billing Software

A complete restaurant billing application built with Python, Streamlit, SQLite, and FPDF. It lets you manage a menu, create orders (with GST and discounts), save sales to a database, and generate printable PDF receipts.

---

## 🚀 Features
- Load menu items automatically from a CSV file on first run.
- Create orders for Dine-In or Takeaway.
- Apply GST and optional discounts; totals are calculated automatically.
- Save each order to a local SQLite database.
- Generate and download a PDF receipt for every order.
- View a sales table and export it as CSV.

---

## 📂 Project Structure (what each part does)
Final_Project/
│
├─ app.py — Entry point that launches the Streamlit UI.
├─ ui/
│  └─ main_ui.py — The Streamlit pages: Billing, Admin, Reports.
├─ utils/
│  ├─ db_utils.py — Database setup and queries (menu + orders).
│  ├─ calculator.py — Subtotal, GST, discount, and total calculations.
│  └─ pdf_generator.py — Builds the PDF receipt file.
├─ data/
│  ├─ menu.csv — Your menu: name, category, price, gst (auto-loaded).
│  └─ receipts/ — Folder where generated PDF receipts are saved.
├─ db/
│  └─ restaurant.db — SQLite database file (auto-created).
└─ .gitignore — Ensures DB, receipts, and caches aren’t committed.

---

## ✅ Requirements
- Python 3.8+ installed
- pip available (comes with Python)
- Internet not required after dependencies are installed

---

## ⚙️ Setup & Run (locally)
1) Clone the repository to your machine.
2) In a terminal, change directory into the project folder.
3) Install dependencies: streamlit, pandas, fpdf.
4) Start the app with Streamlit.
5) Your browser will open the app automatically; if not, copy the URL shown in the terminal into your browser.

Commands to run (type these in your terminal, one per line):
- git clone https://github.com/Paranjay33/Final_Project.git
- cd Final_Project
- pip install streamlit pandas fpdf
- streamlit run app.py

---

## 🖥 How to Use
Billing Page:
- Pick Order Type (Dine-In or Takeaway).
- Enter quantities for items you’re selling.
- Adjust GST and Discount if needed.
- Choose Payment Method and Save Order.
- Click the Download Receipt button to get a PDF.

Admin Panel:
- View the current menu table.
- Add new items (name, category, price, gst).
- Remove an item by selecting its ID and confirming.

Reports:
- See all orders saved to the database (newest first).
- Download the full table as CSV for analysis.

---

## 🧾 Menu CSV Format
Keep your menu file at data/menu.csv with these columns (header row):
name, category, price, gst
Example rows:
Burger, Fast Food, 120, 5
Coke, Beverage, 40, 5

Notes:
- Header names should be exactly: name, category, price, gst (case doesn’t matter; it’s normalized).
- On first run, if the database menu is empty and the CSV exists, items will be loaded automatically.

---

## 🧰 Tips & Troubleshooting
- If the PDF shows “Rs” instead of “₹”: This is by design for compatibility with the default PDF font. To use the ₹ symbol, switch to fpdf2 with a Unicode TTF font.
- If Streamlit is “not recognized”: Make sure Python’s Scripts folder is on PATH, or run with python -m streamlit run app.py.
- If push to GitHub is rejected: Pull first with “git pull origin main --allow-unrelated-histories”, resolve, then push again.

---

## 🔒 Recommended .gitignore (already included)
db/restaurant.db
data/receipts/
__pycache__/
*.pyc
.env

---

## 📄 License
Open-source; you may use and modify for personal or commercial purposes.
