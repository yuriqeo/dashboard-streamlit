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

st.sidebar.header("Filtros")

if "Categoria" in df.columns:
    categorias = df["Categoria"].unique()
    selecao_categoria = st.sidebar.multiselect(
        "Selecione a Categoria: ",
        options = categorias
        default = categorias    
    )
    df_filtrado = df[df["Categoria"].isin(selecao_categoria)]
else:
    df_filtrado = df
    st.sidebar.warning("Coluna 'Categoria' não encontrada no CSV.")