import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

print(df["Age"].mean())
print(df[df["Sex"] == "female"].shape[0])
print(df[df["Age"] > 30].shape[0])
