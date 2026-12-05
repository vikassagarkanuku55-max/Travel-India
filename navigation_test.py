
import streamlit as st

st.title("Travel India Navigation")

pages = [
    "Home",
    "Destinations",
    "Packages",
    "Book a Trip",
    "My Bookings"
]

selected = st.selectbox("Choose a page", pages)

st.write("You selected:", selected)
