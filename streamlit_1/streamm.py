import streamlit as st

st.set_page_config(page_title="Steam Lit App", layout="wide")

st.title("Welcome to Steam Lit!")
st.write("This is your Streamlit application.")

# Example content
st.header("Example Section")
st.write("Your app is now running successfully!")

# Simple interactive element
name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}! 👋")

st.info("✅ The Streamlit app is working and displaying content!")
