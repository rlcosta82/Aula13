import pandas as pd

df_vendas = pd.read_excel('vendas_roupas.xlsx')
print (df_vendas.head())

print(f'\nQuantidade total de peças vendidas: {df_vendas['Unidades Vendidas'].sum()}')

print(f'\nMédia dos preços dos produtos: R$ {df_vendas['Preço por Unidade (R$)'].mean()}')

print('\nMaior valor de Faturamento: ')
valor_max = df_vendas['Faturamento Total (R$)'].max()
print(df_vendas[df_vendas['Faturamento Total (R$)'] == valor_max][['Produto', 'Faturamento Total (R$)']])

print('\nMenor valor de Faturamento: ')
valor_min = df_vendas['Faturamento Total (R$)'].min()
print(df_vendas[df_vendas['Faturamento Total (R$)'] == valor_min][['Produto', 'Faturamento Total (R$)']])

print('\nNível de satisfação baixo: ')
print(df_vendas[df_vendas['Satisfação'] == 'BAIXO'] [['Produto']])

print('\nNível de satisfação muito alto: ')
print(df_vendas[df_vendas['Satisfação'] == 'MUITO ALTO'][['Produto']])

media_fat = df_vendas['Faturamento Total (R$)'].mean()
print('\nPRODUTOS COM FATURAMENTO ACIMA DA MÉDIA: ')
print(df_vendas[df_vendas['Faturamento Total (R$)'] > media_fat])