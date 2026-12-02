# Dados esperados: data/p1p2tfaltas.csv (separador ";" e decimal ",")
# Colunas: Indice do aluno, Prova 1, Prova 2, Trabalho e Frequencia

import sys
import pandas as pd

df = pd.read_csv("data/p1p2tfaltas.csv", sep=";", decimal=",")

indice = int(input("Índice do aluno: "))
filtro = df[df["Indice do aluno"] == indice]

if filtro.empty:
    sys.exit("Aluno não encontrado.")

aluno = filtro.iloc[0]
media = (aluno["Prova 1"] + aluno["Prova 2"] + aluno["Trabalho"]) / 3

# Frequência abaixo de 75% tem desconto de 10 pontos na média
if aluno["Frequencia"] < 75:
    media = media - 10

if media >= 85:
    classificacao = "Excelente"
elif media >= 70:
    classificacao = "Bom"
elif media >= 50:
    classificacao = "Regular"
else:
    classificacao = "Insuficiente"

print(f"Frequência: {aluno['Frequencia']}")
print(f"Média final: {media:.2f}")
print(f"Classificação: {classificacao}")
