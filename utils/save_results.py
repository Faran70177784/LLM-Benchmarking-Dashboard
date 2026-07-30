import os
import pandas as pd

CSV_FILE = "benchmark_results/results.csv"


def save_result(result):

    os.makedirs("benchmark_results", exist_ok=True)

    df = pd.DataFrame([result])

    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:

        df.to_csv(
            CSV_FILE,
            mode="a",
            header=False,
            index=False
        )

    else:

        df.to_csv(
            CSV_FILE,
            index=False
        )