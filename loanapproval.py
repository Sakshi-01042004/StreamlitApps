import streamlit as st
from streamlit.elements.widgets import button

st.title('Loan Approval Application')
st.subheader("Applicant Details")
name =st.text_input('Enter Name')
salary = st.number_input('Enter Salary')
age =st.number_input('Enter Age')
if st.button('Check'):
    if (age>=18 and salary>30000):
        st.balloons()
        st.success("your loan is approved")
    else:
        st.success("your loan is rejected")