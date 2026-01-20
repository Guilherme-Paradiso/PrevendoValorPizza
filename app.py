import streamlit as st #forma de criar apps web com python
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("pizzas.csv")

modelo = LinearRegression()
x = df[["diametro"]]
y = df[["preco"]]

modelo.fit(x, y)

st.title("Prevendo o Valor de um Pizza")
st.divider()

diametro = st.number_input("Digite o tamanho do diametro da pizza: ")

if diametro:
    preco_previsto = modelo.predict([[diametro]])[0][0]
    st.write(f"O valor da pizza com diametro de {diametro:.2f} é de R${preco_previsto:.2f}.")
    st.balloons()