import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.gridspec as gridspec

def load_and_prepare_data():
    df = pd.read_csv('online_retail.csv', encoding='ISO-8859-1')

    # Basic data cleaning and preparation
    df.dropna(subset=['Description', 'CustomerID'], inplace=True) # Drop rows with missing essential info
    df = df[df['Quantity'] > 0] # Remove returns/canceled orders
    df = df[df['UnitPrice'] > 0] # Remove items with no price

    df['total_vendas'] = df['Quantity'] * df['UnitPrice']
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['Month_Year'] = df['InvoiceDate'].dt.to_period('M') # Keep as Period for grouping

    # Calculate monthly revenue
    faturamento_mensal = df.groupby('Month_Year')['total_vendas'].sum().reset_index()
    faturamento_mensal['Month_Year'] = faturamento_mensal['Month_Year'].astype(str) # Convert for plotting

    # Calculate top products by revenue (as used in dashboard)
    top_produtos_financeiro = df.groupby('Description')['total_vendas'].sum().sort_values(ascending=False).head(10).reset_index()

    # Calculate revenue by country and prepare for pie chart (grouping 'Others')
    receita_por_pais = df.groupby('Country')['total_vendas'].sum().sort_values(ascending=False).reset_index()
    total_revenue_overall = receita_por_pais['total_vendas'].sum()
    receita_por_pais['percentage'] = (receita_por_pais['total_vendas'] / total_revenue_overall) * 100
    mask_country_plot = receita_por_pais['percentage'] < 1.5 # Threshold from notebook cell 9ff48e6f
    others_revenue_country_plot = receita_por_pais[mask_country_plot]['total_vendas'].sum()
    plot_data_country = receita_por_pais[~mask_country_plot].copy()
    if others_revenue_country_plot > 0:
        new_row_country = pd.DataFrame({'Country': ['Others'], 'total_vendas': [others_revenue_country_plot], 'percentage': [others_revenue_country_plot / total_revenue_overall * 100]})
        plot_data_country = pd.concat([plot_data_country, new_row_country], ignore_index=True)

    # Calculate total revenue
    faturamento_total_geral = df['total_vendas'].sum()

    return df, faturamento_total_geral, faturamento_mensal, top_produtos_financeiro, receita_por_pais, plot_data_country

if __name__ == '__main__':
    print('Carregando e preparando dados para o Streamlit...')
    df, faturamento_total_geral, faturamento_mensal, top_produtos_financeiro, receita_por_pais, plot_data_country = load_and_prepare_data()

    print(f'Faturamento Total Geral: {faturamento_total_geral:.2f}')
    print('\nPrimeiras 5 linhas do DataFrame (após limpeza e preparo):')
    print(df.head())
    print('\nFaturamento Mensal:')
    print(faturamento_mensal.head())
    print('\nTop 10 Produtos por Faturamento:')
    print(top_produtos_financeiro.head())
    print('\nDados de Faturamento por País (para gráfico de pizza):')
    print(plot_data_country.head())

    # Comentário: As variáveis retornadas por `load_and_prepare_data()` estariam prontas
    # para serem utilizadas em um aplicativo Streamlit, por exemplo, usando st.metric,
    # st.line_chart, st.bar_chart, etc. para visualizar o dashboard.
