# Dados esperados: data/pacientes.csv (separador ";" e decimal ",")
# Colunas: Pulsacao, IMC, Peso, Altura e Colesterol

import pandas as pd

df = pd.read_csv("data/pacientes.csv", sep=";", decimal=",")

def resumo(coluna):
    serie = df[coluna]

    moda = serie.mode().tolist()
    if len(moda) == serie.nunique(): 
        moda = "não há moda (nenhum valor se repete mais que os outros)"

    print(f"-- {coluna} --")
    print(f"média: {serie.mean():.2f}")
    print(f"mediana: {serie.median():.2f}")
    print(f"moda: {moda}")
    print(
        f"Q1 / Q2 / Q3: {serie.quantile(0.25):.2f} / "
        f"{serie.quantile(0.50):.2f} / {serie.quantile(0.75):.2f}"
    )
    print(f"desvio padrão: {serie.std():.2f}")
    print(f"variância: {serie.var():.2f}")
    print(f"amplitude: {serie.max() - serie.min():.2f}\n")

for coluna in ["Pulsacao", "IMC", "Peso", "Altura", "Colesterol"]:
    resumo(coluna)
