import streamlit as st
x=st.radio('Are you a student?',options=['Yes','No'])
if x=='Yes':
    st.write('Student')
else:
    st.write('Not Student')

