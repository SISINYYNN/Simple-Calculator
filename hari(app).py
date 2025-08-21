import streamlit as st

# Title
st.title("🔢 Simple Calculator App")

# Input fields
num1 = st.number_input("Enter the first number:", format="%d")
num2 = st.number_input("Enter the second number:", format="%d")
operator = st.selectbox("Select an operator:", ["+", "-", "*", "/", "//", "%"])

# Button to perform calculation
if st.button("Calculate"):
    try:
        if operator == "+":
            result = num1 + num2
            st.success(f"Addition: {result}")
        elif operator == "-":
            result = num1 - num2
            st.success(f"Subtraction: {result}")
        elif operator == "*":
            result = num1 * num2
            st.success(f"Multiplication: {result}")
        elif operator == "/":
            if num2 == 0:
                st.error("Cannot divide by zero.")
            else:
                result = num1 / num2
                st.success(f"Exact Division: {result}")
        elif operator == "//":
            if num2 == 0:
                st.error("Cannot perform floor division by zero.")
            else:
                result = num1 // num2
                st.success(f"Floor Division: {result}")
        elif operator == "%":
            if num2 == 0:
                st.error("Cannot find modulus with zero.")
            else:
                result = num1 % num2
                st.success(f"Modulus (Remainder): {result}")
        else:
            st.error("❌ Invalid Operator Selected")
    except Exception as e:
        st.error(f"An error occurred: {e}")
