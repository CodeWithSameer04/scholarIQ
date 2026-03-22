import pandas as pd

def load_csv(uploaded):
    try:
        return pd.read_csv(uploaded)
    except:
        return None
