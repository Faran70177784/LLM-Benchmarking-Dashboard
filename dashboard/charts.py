import pandas as pd
import plotly.express as px


def create_bar_chart(data, x, y, title):
    df = pd.DataFrame(data)

    fig = px.bar(
        df,
        x=x,
        y=y,
        title=title,
        text=y,
    )

    fig.update_layout(
        xaxis_title=x,
        yaxis_title=y,
    )

    return fig