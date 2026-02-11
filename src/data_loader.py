import pandas as pd

def load_orders(path, sheet_name="Day 1"):
    return pd.read_excel(path, sheet_name=sheet_name)

def load_time_matrix(path, sheet_name="Φύλλο1"):
    df = pd.read_excel(path, sheet_name=sheet_name, header=None)
    df = df.iloc[1:, 1:].reset_index(drop=True)

    n = len(df)
    df.columns = range(n)
    df.index = range(n)

    return df
