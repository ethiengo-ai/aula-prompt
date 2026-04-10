import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data():
    df = pd.read_csv('online_retail.csv', encoding='ISO-8859-1')
    df['total_vendas'] = df['Quantity'] * df['UnitPrice']
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['Month_Year'] = df['InvoiceDate'].dt.to_period('M').astype(str)
    return df

if __name__ == '__main__':
    print('Carregando dados...')
    df = load_data()
    faturamento_total = df['total_vendas'].sum()
    print(f'Faturamento Total: {faturamento_total:.2f}')
    # Aqui você pode adicionar lógica para Streamlit ou Dash futuramente
