import streamlit as st

st.title("Hello World")
st.subheader("Please add your imformation")
NAME=st.text_input("Type your name")
st.text_area("Type your Address")
vasa = st.selectbox("Select your Language",["HINDI","ENGLISH","BENGALI"])
submitbutton=st.button("SUBMIT")
if submitbutton:
  st.write(f"Your name is {NAME} YOU HAVE SUBMITED SUCCESSFULLY")
  st.success("YOU HAVE SUBMITED SUCCESSFULLY")
else: 
  st.warning("Enter Submit Button")