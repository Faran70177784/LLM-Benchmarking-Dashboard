import os
import pandas as pd

CSV_FILE = "benchmark_results/results.csv"


def load_results():

    if os.path.exists(CSV_FILE):

        return pd.read_csv(CSV_FILE)

    return pd.DataFrame()