import streamlit as st

# Function
def add(a, b):
    return a + b

# UI
st.title("Simple Addition App")

# Inputs
num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

# Button
if st.button("Calculate Sum"):
    result = add(num1, num2)
    st.success(f"Sum is: {result}")