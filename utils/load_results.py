import os
import pandas as pd
from pandas.errors import EmptyDataError

CSV_FILE = "benchmark_results/results.csv"


def load_results():

    if not os.path.exists(CSV_FILE):
        return pd.DataFrame()

    try:
        return pd.read_csv(CSV_FILE)

    except EmptyDataError:
        return pd.DataFrame()