# Dados esperados: data/vendas_supermercado.csv (separador ";" e decimal ",")
# Colunas: Loja, Categoria, Preco_Unitario e Quantidade

import pandas as pd

df = pd.read_csv("data/vendas_supermercado.csv", sep=";", decimal=",")
df["Receita"] = df["Preco_Unitario"] * df["Quantidade"]

estatisticas = df.groupby("Categoria")["Receita"].agg(["mean", "median", "std", "var"])
estatisticas.columns = ["Média", "Mediana", "Desvio padrão", "Variância"]

print("Estatísticas da receita por categoria:")
print(estatisticas.round(2))
