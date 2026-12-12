import pandas as pd

def make_dataframe(path):
    dataset = pd.read_csv(path, sep=";")
    dataset = dataset.dropna(subset=["Longitude", "Latitude"])

    return dataset