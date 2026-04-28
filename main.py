import streamlit as st
import yfinance as yf
st.title("mi primer app en streamlit")

#SLIDER WITH BUSINESS CONTEXT

acciones = st.selectbox(
    "Acciones",
    options=["F", "AAPL", "MSFT" ],
    help= "select one stock."
)
datos= yf.download (acciones)["Close"]
print (datos)
st.data