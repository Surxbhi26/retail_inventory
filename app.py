# app.py - Retail Inventory & Stock Management (Streamlit + DB-API)
# Run: streamlit run app.py
import pandas as pd
import streamlit as st
import db

st.title("Retail Inventory Management System")

# Database selection
choice = st.selectbox("Select Database", ["SQLite", "MySQL"])
try:
    db.create_table(choice)
    st.success(f"Connected to {choice}")
except Exception as e:
    st.error(f"Connection failed: {e}")
    st.stop()

# Navigation
menu = st.radio("Navigation", ["Create", "Read", "Update", "Delete"], horizontal=True)
COLS = ["ID", "Name", "Category", "Price", "Quantity"]
CATEGORIES = ["Fruits", "Grocery", "Dairy", "Beverages", "Stationery", "Other"]

# CREATE
if menu == "Create":
    st.subheader("Add New Product")
    with st.form("add"):
        pid = st.number_input("Product ID", min_value=1, step=1)
        name = st.text_input("Product Name")
        category = st.selectbox("Category", CATEGORIES)
        price = st.number_input("Price", min_value=0.0)
        qty = st.number_input("Quantity", min_value=0, step=1)
        if st.form_submit_button("Insert Record"):
            if not name.strip():
                st.error("Product name is required.")
            elif price <= 0:
                st.error("Price must be greater than 0.")
            else:
                try:
                    db.insert(choice, int(pid), name.strip(), category, price, int(qty))
                    st.success("Product inserted successfully!")
                except Exception as e:
                    st.error(f"Error: {e}")

# READ
elif menu == "Read":
    st.subheader("View Products")
    cat = st.selectbox("Search by Category", ["All"] + CATEGORIES)
    rows = db.display(choice) if cat == "All" else db.search(choice, cat)
    if rows:
        st.dataframe(pd.DataFrame(rows, columns=COLS), hide_index=True)
    else:
        st.info("No records found.")

# UPDATE
elif menu == "Update":
    st.subheader("Update Product")
    pid = st.number_input("Enter Product ID", min_value=1, step=1)
    rec = db.get_by_id(choice, int(pid))
    if rec is None:
        st.warning("No product found with this ID.")
    else:
        with st.form("edit"):
            name = st.text_input("Product Name", rec[1])
            category = st.selectbox("Category", CATEGORIES,
                                    index=CATEGORIES.index(rec[2]) if rec[2] in CATEGORIES else 0)
            price = st.number_input("Price", min_value=0.0, value=float(rec[3]))
            qty = st.number_input("Quantity", min_value=0, step=1, value=int(rec[4]))
            if st.form_submit_button("Update Record"):
                try:
                    db.update(choice, int(pid), name.strip(), category, price, int(qty))
                    st.success("Product updated successfully!")
                except Exception as e:
                    st.error(f"Error: {e}")

# DELETE
elif menu == "Delete":
    st.subheader("Delete Product")
    pid = st.number_input("Enter Product ID", min_value=1, step=1)
    rec = db.get_by_id(choice, int(pid))
    if rec is None:
        st.warning("No product found with this ID.")
    else:
        st.dataframe(pd.DataFrame([rec], columns=COLS), hide_index=True)
        confirm = st.checkbox("I confirm I want to delete this product")
        if st.button("Delete Record", disabled=not confirm):
            try:
                db.delete(choice, int(pid))
                st.success("Product deleted successfully!")
            except Exception as e:
                st.error(f"Error: {e}")
