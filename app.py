import streamlit as st
from project import get_answer

st.title("AI Root Cause Analysis Assistant")

st.write("Enter your error/log below:")

query = st.text_input("Error:")

if query:
    result = get_answer(query)
    
    st.subheader("AI Analysis:")
    st.write(result)