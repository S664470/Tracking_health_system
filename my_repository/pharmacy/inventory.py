import streamlit as st
import pandas as pd

st.header("💊 Pharmacy Inventory")
st.write(f"Welcome, {st.session_state.role}")

# بيانات وهمية للمخزون
inventory = pd.DataFrame({
    "Medicine": ["Paracetamol", "Amoxicillin", "Ibuprofen", "Insulin"],
    "Quantity": [120, 45, 80, 20],
    "Unit": ["Tablet", "Capsule", "Tablet", "Vial"],
    "Expiry": ["2026-01-01", "2025-12-15", "2025-11-30", "2025-09-10"]
})

# عرض الجدول
st.subheader("📦 Current Stock")
st.dataframe(inventory)

# تنبيه للكميات القليلة
low_stock = inventory[inventory["Quantity"] < 30]
if not low_stock.empty:
    st.warning("⚠️ Low stock alert!")
    st.dataframe(low_stock)

# نموذج إضافة دواء جديد
st.subheader("➕ Add New Medicine")
with st.form("add_medicine"):
    med_name = st.text_input("Medicine Name")
    quantity = st.number_input("Quantity", min_value=0)
    unit = st.selectbox("Unit", ["Tablet", "Capsule", "Vial", "Syrup"])
    expiry = st.date_input("Expiry Date")
    submitted = st.form_submit_button("Add")
    if submitted:
        st.success(f"{med_name} added to inventory.")

