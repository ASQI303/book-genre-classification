"""
Week 6 demo: a small Streamlit page for the book-category API.
Start the API first (`make api`), then run `streamlit run deployment/app.py`.
Streamlit is only needed for this demo, so it is not in requirements.txt.
"""
import requests
import streamlit as st

st.title("Book category predictor")

title = st.text_input("Enter a book title:")

if st.button("Predict") and title.strip():
    response = requests.post("http://localhost:8000/predict", json={"title": title}, timeout=10)
    response.raise_for_status()
    st.write("Prediction:", response.json()["predicted_category"])
