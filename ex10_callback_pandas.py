import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

def contar_sobreviventes(df):
    return df[df["Survived"] == 1].shape[0]

def processar(df, funcao):
    return funcao(df)

print(processar(df, contar_sobreviventes))