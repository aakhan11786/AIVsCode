
import streamlit as st

st.title("My first Streamlit app created by Parkash Senapati")

st.write()

st.header("selevct number")
number = st.slider("Pick number",0,100,5)

st.subheader("Result")

squarNumber = number * number


