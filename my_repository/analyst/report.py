import streamlit as st
import pandas as pd
import matplotlib as plt

# أول محرر بيانات
edited_df = st.data_editor(
    initial_data,
    column_config=column_config,
    num_rows="dynamic",
    key="feature_editor_main_1"  # مفتاح فريد
)

# محرر بيانات ثاني (مثلاً لقائمة ألوان)
edited_colors = st.data_editor(
    ["red", "green", "blue"],
    num_rows="dynamic",
    key="color_editor_1"  # مفتاح مختلف
)
