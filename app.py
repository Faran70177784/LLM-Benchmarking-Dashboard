import streamlit as st

st.set_page_config(
    page_title="LLM Benchmarking Dashboard",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 LLM Benchmarking Dashboard")

st.write(
    "Compare open-source Large Language Models "
    "based on inference performance."
)

st.sidebar.header("Settings")

model_name = st.sidebar.selectbox(
    "Choose Model",
    [
        "TinyLlama",
        "Qwen2.5",
        "SmolLM2"
    ]
)

prompt = st.text_area(
    "Enter your prompt",
    "Explain Artificial Intelligence."
)

if st.button("Generate"):

    st.success("Model selected: " + model_name)

    st.info("Prompt")

    st.write(prompt)

    st.subheader("Generated Response")

    st.write(
        "Response will appear here after model integration."
    )

from dashboard.metrics import show_metrics

show_metrics(
    latency=1.83,
    memory=612,
    tokens=81,
    speed=44.3
)

from dashboard.charts import latency_chart

chart_data = [
    {
        "Model": "TinyLlama",
        "Latency": 1.83
    },
    {
        "Model": "Qwen2.5",
        "Latency": 2.71
    },
    {
        "Model": "SmolLM2",
        "Latency": 1.24
    }
]

st.plotly_chart(
    latency_chart(chart_data),
    use_container_width=True
)