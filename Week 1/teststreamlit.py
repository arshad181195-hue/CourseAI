import streamlit as st

st.title("My First Streamlit App")
st.header("Hello, welcome to my first Streamlit application!")
st.markdown("This app demonstrates how to create a simple web application using Streamlit.")

name = st.text_input("Enter your name:")
st.write(f"Hello, {name}!")

age = st.slider("Select your age:", 0, 100, 25)
st.write(f"You are {age} years old.")

city = st.selectbox("Select your city:", ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"])
st.write(f"You selected: {city}")


if st.button("Submit"):
    st.success(f"Thank you for submitting your information, {name}!")
