import streamlit as st
import pandas as pd
import plotly.express as px
import kagglehub, os

st.set_page_config(page_title="Dashboard de Vendas", layout="wide")

# Baixar dataset (caso não exista localmente)
path = kagglehub.dataset_download("vivek468/superstore-dataset-final")
df = pd.read_csv(f"{path}/Sample - Superstore.csv", encoding='latin-1')
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
df['order_date'] = pd.to_datetime(df['order_date'])
df['ship_date'] = pd.to_datetime(df['ship_date'])

# Filtros laterais
st.sidebar.header("Filtros")
region = st.sidebar.multiselect("Região:", df['region'].unique())
category = st.sidebar.multiselect("Categoria:", df['category'].unique())

# Aplicar filtros
filtered_df = df.copy()
if region:
    filtered_df = filtered_df[filtered_df['region'].isin(region)]
if category:
    filtered_df = filtered_df[filtered_df['category'].isin(category)]

# KPIs principais
total_sales = filtered_df['sales'].sum()
total_profit = filtered_df['profit'].sum()
total_orders = len(filtered_df)

st.title("📊 Dashboard de Vendas - Superstore")
col1, col2, col3 = st.columns(3)
col1.metric("💰 Vendas Totais", f"${total_sales:,.2f}")
col2.metric("📈 Lucro Total", f"${total_profit:,.2f}")
col3.metric("🧾 Pedidos", total_orders)

# Gráficos
sales_region = px.bar(filtered_df.groupby('region')['sales'].sum().reset_index(),
                      x='region', y='sales', color='region', title="Vendas por Região")

sales_category = px.pie(filtered_df, names='category', values='sales', title='Distribuição de Vendas por Categoria')

monthly = filtered_df.groupby(filtered_df['order_date'].dt.to_period('M'))['sales'].sum().reset_index()
monthly['order_date'] = monthly['order_date'].astype(str)
sales_time = px.line(monthly, x='order_date', y='sales', title='Vendas ao Longo do Tempo')

st.plotly_chart(sales_region, use_container_width=True)
st.plotly_chart(sales_category, use_container_width=True)
st.plotly_chart(sales_time, use_container_width=True)
