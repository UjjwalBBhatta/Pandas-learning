import pandas as pd
df = pd.read_csv("Titanic.csv")

print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
df.to_csv("Titanic_copy.csv", index=False)

head= df.head(10)
tail = df.tail(10)
print(head)
print(tail)


