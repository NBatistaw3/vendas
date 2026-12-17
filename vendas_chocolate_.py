# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 10:27:56 2026

@author: nathi
"""

import pandas as pd
import numpy as np

chocolate_sales = pd.read_csv(r'C:/Users/nathi/Downloads/vendas_chocolate/Projeto Exercício de Revisão - Vendas_Chocolate.csv', sep=';', encoding='utf-8')
chocolate_sales.info()

pd.set_option("display.max.columns", None)
chocolate_sales.head()
chocolate_sales = chocolate_sales.drop(columns='Data de Hoje')

chocolate_sales['Data'] = pd.to_datetime(chocolate_sales['Data'], format='%d/%m/%Y')

chocolate_sales.info()
chocolate_sales = chocolate_sales.dropna()

chocolate_sales['Valor'] = (
    chocolate_sales['Valor']
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)

chocolate_sales = chocolate_sales.drop_duplicates()

chocolate_sales = chocolate_sales.reset_index(drop=True)

chocolate_sales.describe()

# crescimento de vendas

import plotly.express as px

chocolate_sales['Mês'] = chocolate_sales['Data'].dt.to_period('M')
chocolate_sales['Ano'] = chocolate_sales['Data'].dt.year


vendas_mes = chocolate_sales[['Mês', 'Valor']]
vendas_mes = vendas_mes.groupby('Mês', as_index=False).sum()
vendas_mes = vendas_mes.copy()
vendas_mes["Mês"] = vendas_mes["Mês"].astype(str)

grafico = px.bar(vendas_mes, x=vendas_mes['Mês'], y='Valor')
grafico.show(renderer="browser")

# ticket medio anual

vendas_anuais = chocolate_sales[['Ano', 'Valor', 'Caixas Enviadas']]
vendas_anuais = vendas_anuais.groupby('Ano', as_index=False).sum()
display(vendas_anuais)
vendas_anuais['Ticket Médio'] = vendas_anuais['Valor'] / vendas_anuais['Caixas Enviadas']
vendas_anuais['% Crescimento do Valor'] = vendas_anuais['Valor'].pct_change() #calcula a variação em relação ao valor anterior

vendas_anuais.head()

#analise por produto

produtos_ano_df = chocolate_sales[['Ano', 'Produto', 'Valor']]
produtos_ano_df = produtos_ano_df.groupby(['Ano', 'Produto'], as_index=False).sum()

grafico_produto = px.line(produtos_ano_df, x='Ano', y='Valor', color='Produto')
grafico_produto.show(renderer='browser')
