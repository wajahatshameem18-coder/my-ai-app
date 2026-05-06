import streamlit as st

st.title("My AI Editor")
demand = st.text_input("Enter your demand:")
if st.button("Submit"):
    st.success(f"Task received: {demand}")
