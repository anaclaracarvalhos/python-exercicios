# Dados esperados: data/vendas_supermercado.csv (separador ";" e decimal ",")
# Colunas: Loja, Categoria, Preco_Unitario e Quantidade

import pandas as pd

df = pd.read_csv("data/vendas_supermercado.csv", sep=";", decimal=",")
df["Receita"] = df["Preco_Unitario"] * df["Quantidade"]

faturamento_loja = df.groupby("Loja")["Receita"].mean().sort_values(ascending=False)
print("Faturamento médio por loja:")
print(faturamento_loja.round(2))

faturamento_loja_categoria = df.groupby(["Loja", "Categoria"])["Receita"].mean()
print("\nFaturamento médio por loja e categoria:")
print(faturamento_loja_categoria.round(2))

preco_bebidas = df[df["Categoria"] == "Bebidas"].groupby("Loja")["Preco_Unitario"].mean()
print("\nLoja com as bebidas mais caras:", preco_bebidas.idxmax())
