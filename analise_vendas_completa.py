import pandas as pd
import matplotlib.pyplot as plt
dados = {
    "pedido_id": [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
    "data": [
        "2024-01-01","2024-01-01","2024-01-02","2024-01-02","2024-01-03",
        "2024-01-03","2024-01-04","2024-01-04","2024-01-05","2024-01-05",
        "2024-01-06","2024-01-06","2024-01-07","2024-01-07","2024-01-07"
    ],
    "produto": [
        "Notebook","Mouse","Teclado","Notebook","Mouse",
        "Teclado","Monitor","Notebook",None,"Mouse",
        "Teclado","Monitor","Notebook","Mouse","Teclado"
    ],
    "categoria": [
        "Eletrônicos","Acessórios","Acessórios","Eletrônicos","Acessórios",
        "Acessórios","Eletrônicos","Eletrônicos","Acessórios","Acessórios",
        "Acessórios","Eletrônicos","Eletrônicos","Acessórios","Acessórios"
    ],
    "preco": [3000,50,150,3000,50,150,1200,3000,50,50,150,1200,3000,50,150],
    "quantidade": [1,2,1,1,None,2,1,1,3,2,1,1,1,None,2]
}

df = pd.DataFrame(dados)
def sep():
    print(35 * '-=-')

#vendo valores nulos:
sep()
print('Valores Nulos:')
print(df.isnull().sum())
sep()
print('Valores Duplicados:')
print(df.duplicated().sum())
sep()
#limpando dados:
df['produto'] = df['produto'].fillna('Desconhecido')
df['quantidade'] = df['quantidade'].fillna(0)
df['data'] = pd.to_datetime(df['data'])
print('Dados Limpos:')
print(df)
sep()
#criando coluna faturamento:
df['faturamento'] = df['preco'] * df['quantidade']
print('Coluna Faturamento:')
print(df['faturamento'])
sep()
#buscando faturamento total:
faturamento_total = df['faturamento'].sum()
print('faturamento total:')
print(faturamento_total)
sep()
#buscando vendas por produto:
vendas_produto = (df.groupby('produto')['quantidade']
                  .sum()
                  .reset_index(name='quantidade_venda')
                  .sort_values(by='quantidade_venda', ascending=False))
#buscando produto mais vendido:
produto_mais_vendido = vendas_produto.head(1)
print('Produto mais Vendido:')
print(produto_mais_vendido)
sep()
#vendas por dia:
vendas_dia = (df.groupby('data')['quantidade']
              .sum()
              .reset_index(name='quantidade_venda')
              .sort_values(by='data', ascending=True))
print('Vendas por Data:')
print(vendas_dia)
sep()
#Faturamento por dia:
faturamento_dia = (df.groupby('data')['faturamento']
                   .sum()
                   .reset_index()
                   .sort_values(by='data', ascending=True))
print('faturamento por dia:')
print(faturamento_dia)
sep()
#faturamento por categoria:
faturamento_categoria = (df.groupby('categoria')['faturamento']
                         .sum()
                         .reset_index()
                         .sort_values(by='faturamento', ascending=False))
#grafico de linha Faturamento por dia:
ax = faturamento_dia.plot(kind='line', x='data', y='faturamento', figsize=(8,5), color='lightblue', marker='o', linewidth=3)
for i in range(len(faturamento_dia["faturamento"])):
    ax.text(faturamento_dia["data"].iloc[i],
            faturamento_dia["faturamento"].iloc[i],
            str(f'R${faturamento_dia["faturamento"].iloc[i]:,.0f}'),
            ha='center',
            va='bottom')
plt.title('Faturamento por Data')
plt.xlabel('Datas')
plt.ylabel('Faturamentos')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

plt.show()
#grafico de barras top produtos:
top_produtos = vendas_produto.head(3)
top_produtos.plot(kind='bar', x='produto', y='quantidade_venda', figsize=(8,5), color='lightgreen')
for i, valor in enumerate(top_produtos['quantidade_venda'].head(3)):
    plt.text(i, valor, str(f'{valor}'), ha='center', va='bottom')
plt.title('Top Produtos mais Vendidos')
plt.xlabel('Produtos')
plt.ylabel('Vendas')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

plt.show()
#grafico de barras faturamento por categoria:
faturamento_categoria.plot(kind='bar', x='categoria', y='faturamento', figsize=(8,5), color='gray')
for i, valor in enumerate(faturamento_categoria['faturamento']):
    plt.text(i, valor, str(f'R${valor:,.0f}'), ha='center', va='bottom')
plt.title('Faturamentos por Categorias')
plt.xlabel('Categorias')
plt.ylabel('Faturamentos')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

plt.show()