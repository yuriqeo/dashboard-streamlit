import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard de Vendas", page_icon="📊", layout="wide")

st.title("Dashboard Interativo de Análise de Dados",  text_alignment="center")
st.write("Faça o upload de um arquivo CSV para visualizar as estatísticas e gráficos.")

uploaded_file=st.file_uploader("Escolha um arquivo CSV", type="csv")

if uploaded_file is not None:
    try:
        df=pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Erro ao ler o arquivo {e}")
        st.stop()
else:
    st.info("Aguardando upload... Exibindo dados de exemplo abaixo:")
    try:
        df = pd.read_csv("data/exemplo.csv")
    except FileNotFoundError:
        st.warning("Arquivo de exemplo não encontrado.")
        st.stop
