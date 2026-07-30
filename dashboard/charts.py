import plotly.express as px
import pandas as pd


def latency_chart(data):

    df = pd.DataFrame(data)

    fig = px.bar(
        df,
        x="Model",
        y="Latency",
        title="Model Latency Comparison"
    )

    return fig