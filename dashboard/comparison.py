import streamlit as st


def show_summary(df):

    if df.empty:
        st.info("No benchmark results available.")
        return

    required_columns = [
        "Model",
        "Latency",
        "Memory_MB",
        "Tokens_Per_Second"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        st.warning(
            f"Benchmark history is missing required columns: {', '.join(missing)}"
        )
        return

    st.subheader("🏆 Benchmark Summary")

    fastest = df.loc[df["Latency"].idxmin()]
    fastest_speed = df.loc[df["Tokens_Per_Second"].idxmax()]
    lowest_memory = df.loc[df["Memory_MB"].idxmin()]

    col1, col2, col3 = st.columns(3)

    col1.success(
        f"Fastest Model\n\n{fastest['Model']}\n{fastest['Latency']} s"
    )

    col2.info(
        f"Highest Speed\n\n{fastest_speed['Model']}\n{fastest_speed['Tokens_Per_Second']} tok/s"
    )

    col3.warning(
        f"Lowest Memory\n\n{lowest_memory['Model']}\n{lowest_memory['Memory_MB']} MB"
    )