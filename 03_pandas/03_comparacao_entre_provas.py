# Dados esperados: data/p1p2tfaltas.csv (separador ";" e decimal ",")
# Colunas: Indice do aluno, Prova 1 e Prova 2

import sys
import pandas as pd

df = pd.read_csv("data/p1p2tfaltas.csv", sep=";", decimal=",")

indice = int(input("Índice do aluno: "))
filtro = df[df["Indice do aluno"] == indice]

if filtro.empty:
    sys.exit("Aluno não encontrado.")

aluno = filtro.iloc[0]
prova1 = aluno["Prova 1"]
prova2 = aluno["Prova 2"]

print(f"Prova 1: {prova1}")
print(f"Prova 2: {prova2}")

if prova2 > prova1:
    print("O aluno melhorou")
    print(f"A segunda prova foi {prova2 - prova1:.1f} pontos maior")
elif prova2 < prova1:
    print("O aluno piorou")
    print(f"A primeira prova foi {prova1 - prova2:.1f} pontos maior")
else:
    print("O aluno manteve a mesma nota")
