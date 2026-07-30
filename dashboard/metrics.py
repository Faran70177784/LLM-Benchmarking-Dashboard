import streamlit as st


def show_metrics(
    latency,
    memory,
    tokens,
    speed
):
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Latency", f"{latency:.2f}s")

    c2.metric("Memory", f"{memory:.2f} MB")

    c3.metric("Tokens", tokens)

    c4.metric("Tokens/sec", speed)