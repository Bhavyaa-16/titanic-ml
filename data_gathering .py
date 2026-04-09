import pandas as pd

def load_data():
    df = pd.read_csv("titanic.csv")
    print(df.head())
    print(df.info())
    print(df.describe())
    return df