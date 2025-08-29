# analise_vendas.py

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# O Curso ele pode ser usado em python para outros tipos de bancos de dados como sqlserver, mysql e etc
conexao = sqlite3.connect('dados_vendas.db')
cursor = conexao.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS vendas1 (
    id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
    data_venda DATE,
    produto TEXT,
    categoria TEXT,
    valor_venda REAL
)
''')

# Inserindo dados de exemplo
cursor.execute('''
INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES
('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
('2023-01-05', 'Produto B', 'Roupas', 350.00),
('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
('2023-03-15', 'Produto D', 'Livros', 200.00),
('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
('2023-04-02', 'Produto F', 'Roupas', 400.00),
('2023-05-05', 'Produto G', 'Livros', 150.00),
('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
('2023-07-20', 'Produto I', 'Roupas', 600.00),
('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
('2023-09-30', 'Produto K', 'Livros', 300.00),
('2023-10-05', 'Produto L', 'Roupas', 450.00),
('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
('2023-12-20', 'Produto N', 'Livros', 250.00);
''')

conexao.commit()


# Carregar os dados para um DataFrame
df_vendas = pd.read_sql_query("SELECT * FROM vendas1", conexao)

# Converter data para datetime
df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])

# Criar coluna com o mês
df_vendas['mes'] = df_vendas['data_venda'].dt.to_period('M')


# Total por categoria
vendas_por_categoria = df_vendas.groupby('categoria')['valor_venda'].sum().sort_values(ascending=False)

# Total por mês
vendas_mensais = df_vendas.groupby('mes')['valor_venda'].sum()

# Produtos mais vendidos
produto_top = df_vendas.groupby('produto')['valor_venda'].sum().sort_values(ascending=False)


sns.set(style="whitegrid")

# Gráfico de vendas por categoria
plt.figure(figsize=(8, 5))
sns.barplot(x=vendas_por_categoria.index, y=vendas_por_categoria.values, palette='viridis')
plt.title('Total de Vendas por Categoria')
plt.xlabel('Categoria')
plt.ylabel('VTotal (R$)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Gráfico de vendas por mês
plt.figure(figsize=(10, 5))
vendas_mensais.plot(kind='line', marker='o', color='green')
plt.title('Total Mensal')
plt.xlabel('Mês')
plt.ylabel('Total (R$)')
plt.grid(True)
plt.tight_layout()
plt.show()
