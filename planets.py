import streamlit as st

st.title("⚖️ Calculadora de peso em outros planetas")


weight_on_earth = st.number_input("Seu peso na terra 🌎", min_value=0.0)

gravity_factors = {
    "Mercury": 0.38,
    "Venus": 0.91,
    "Mars": 0.38,
    "Jupiter": 2.34,
    "Saturn": 1.06,
    "Uranus": 0.92,
    "Neptune": 1.19,
}

col1, col2 = st.columns(2)
with col1:
    weight_on_mercury = st.number_input("Seu peso em Mercúrio 🟤", value=weight_on_earth*gravity_factors["Mercury"], disabled=True)
    weight_on_venus = st.number_input("Seu peso em Vênus 🟠", value=weight_on_earth*gravity_factors["Venus"], disabled=True)
    weight_on_mars = st.number_input("Seu peso em Marte 🔴", value=weight_on_earth*gravity_factors["Mars"], disabled=True)
    weight_on_jupiter = st.number_input("Seu peso em Júpiter 🟠💨", value=weight_on_earth*gravity_factors["Jupiter"], disabled=True)

with col2:
    weight_on_saturn = st.number_input("Seu peso em Saturno 🪐", value=weight_on_earth*gravity_factors["Saturn"], disabled=True)
    weight_on_uranus = st.number_input("Seu peso em Urano 🔵", value=weight_on_earth*gravity_factors["Uranus"], disabled=True)
    weight_on_neptune = st.number_input("Seu peso em Netuno 🔵🌊", value=weight_on_earth*gravity_factors["Neptune"], disabled=True)
