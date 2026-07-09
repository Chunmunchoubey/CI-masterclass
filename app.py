import streamlit as st

# Streamlit UI
st.title("CI-masterclass")
st.write("This project is to demonstrate and end to end implementation of Continuous Integration")

# Get user input
n = st.number_input("Enter a integer", value=1, step=1)

# Calculate results
Square = n**2
cube = n**3
fifth_power = n**5

# Display results
st.write(f"The square of {n} is {Square}")
st.write(f"The cube of {n} is {cube}")
st.write(f"The fifth power of {n} is {fifth_power}")