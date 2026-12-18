import streamlit as st
st.title("Simple Calculator")
number1 = st.number_input("Enter first number")
number2 = st.number_input("Enter second number")
operation=st.selectbox("Select operation",["Addition(+)","Subtraction(-)","Multiplication(*)","Division(/)"])
if st.button("Calculate"):
    if operation=="Addition(+)":
        result=number1 + number2
    elif operation=="Subtraction(-)":
        result= number1 - number2
    elif operation=="Multiplication(*)":
        result= number1 * number2
    elif operation=="Division(/)":
        result= number1 / number2
    else:
        st.error("Please enter a valid operation")

    if result is not None:
        st.success(f"Result: {result}")