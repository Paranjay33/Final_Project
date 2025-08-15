import streamlit as st
from ui import main_ui

st.set_page_config(
    page_title="Restaurant Billing Software",
    page_icon="🍽",
    layout="wide"
)

def main():
    st.sidebar.title("🍴 Restaurant Billing")
    main_ui.run_ui()

if __name__ == "__main__":
    main()
