import streamlit as st

st.title("Hello" )

st.write("me simran")

age =st.slider("select the age" , 1 ,100)

if st.button("select"):
    st.write("your" , age )