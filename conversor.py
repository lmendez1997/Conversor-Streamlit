import streamlit as st

st.title("Conversor de Unidades Monetarias")

lempiras = st.number_input("Ingrese la cantidad en Lempiras:", min_value=0.0,)

if st.button("Conversion"):
    dolares = lempiras / 26.00
    st.write(f"La equivalente en Dolares es: {dolares:.2f}")