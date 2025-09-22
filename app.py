import streamlit as st
import pandas as pd 
import plotly.express as px

datos = pd.read_csv("data/vehicles_us.csv")

st.header("Analisis de anuncios de ventas de autos")

tabla_check = st.checkbox("mostrar datos")
hist_check = st.checkbox("mostrar histograma")
disp_check = st.checkbox("mostrar grafico de dispersión")

if tabla_check:
    st.write("EDA: tabla de datos")
    st.dataframe(datos)

if hist_check:
    st.write("distribución de odometro de auto en venta")

    min_odo = int(datos["odometer"].min())
    max_odo = int(datos["odometer"].max())

    rango_odo = st.slider(
        "Selecciona rango deseado de odometro",
        min_value = min_odo,
        max_value = max_odo,
        value = (min_odo,max_odo)
    )
    
    hist_fil = datos.query(f"odometer >= {rango_odo[0]} and odometer <= {rango_odo[1]}")
    
    hist = px.histogram(hist_fil["odometer"])
    st.plotly_chart(hist)


if disp_check:
    fig = px.scatter(datos, x="odometer", y="price")
    st.plotly_chart(fig)



