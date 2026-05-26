import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Gráfico no Streamlit")

st.write("Este aplicativo lê um arquivo CSV e mostra um gráfico a partir dos dados.")

df = pd.read_csv("vendas.csv")

st.subheader("Tabela de dados")
st.dataframe(df)

st.subheader("Gráfico de Vendas por Mês")

fig, ax = plt.subplots()
ax.bar(df["Mes"], df["Vendas"])

ax.set_xlabel("Mês")
ax.set_ylabel("Vendas")
ax.set_title("Vendas por Mês")

plt.xticks(rotation=45)

st.pyplot(fig)