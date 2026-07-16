import streamlit as st
import pandas as pd

st.set_page_config(page_title="Teste KPI", page_icon="📊", layout="centered")

st.title("📊 Teste de Deploy — Uni.co Style")
st.write("Se você está vendo essa página, o deploy funcionou! 🎉")

st.divider()

# Dados de exemplo, simulando uma estrutura de KPI simples
dados = pd.DataFrame({
    "Categoria": ["Cobertura", "Sortimento", "Faturamento"],
    "Realizado": [82, 65, 91],
    "Meta Bronze": [70, 60, 80],
})

st.subheader("Exemplo de KPI (dados fictícios)")
st.bar_chart(dados.set_index("Categoria"))

st.dataframe(dados, use_container_width=True)

st.divider()
st.caption("Próximo passo: substituir esses dados fictícios pelo upload real e pelo motor de regras da BIC.")
