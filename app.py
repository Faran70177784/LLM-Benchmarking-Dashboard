import streamlit as st

from config import MODELS
from models.loader import load_model
from models.inference import generate_response

from utils.memory import get_memory_usage
from utils.system_info import get_system_info
from utils.save_results import save_result
from utils.load_results import load_results

from dashboard.metrics import show_metrics
from dashboard.charts import create_bar_chart
from dashboard.comparison import show_summary

# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------
st.set_page_config(
    page_title="LLM Benchmarking Dashboard",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------------------------------
# Load CSS file
# ----------------------------------------------------

def load_css():
    with open("styles.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# ----------------------------------------------------
# Title
# ----------------------------------------------------
st.title("🤖 LLM Benchmarking Dashboard")

st.caption(
    "Benchmark and compare open-source Large Language Models "
    "using latency, memory usage, and generation speed."
)

st.divider()

# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------
st.sidebar.header("⚙️ Settings")

model_name = st.sidebar.selectbox(
    "Choose Model",
    list(MODELS.keys())
)

st.sidebar.divider()

st.sidebar.subheader("💻 System Information")

system = get_system_info()

st.sidebar.write(f"**CPU:** {system['CPU']}")
st.sidebar.write(f"**RAM:** {system['RAM (GB)']} GB")
st.sidebar.write(f"**CPU Usage:** {system['CPU Usage (%)']}%")
st.sidebar.write(f"**RAM Usage:** {system['RAM Usage (%)']}%")

# ----------------------------------------------------
# Prompt
# ----------------------------------------------------
prompt = st.text_area(
    "Enter your prompt",
    "Explain Artificial Intelligence."
)

# ----------------------------------------------------
# Generate Button
# ----------------------------------------------------
if st.button("🚀 Generate"):

    with st.spinner("Loading model and generating response..."):

        tokenizer, model = load_model(
            MODELS[model_name]
        )

    memory_before = get_memory_usage()

    result = generate_response(
        model,
        tokenizer,
        prompt
    )

    memory_after = get_memory_usage()

    memory_used = round(
        memory_after - memory_before,
        2
    )

    st.success(f"Model Selected: {model_name}")

    st.subheader("📝 Generated Response")

    with st.container():
        st.write(result["response"])

    # -----------------------
    # Metrics
    # -----------------------
    show_metrics(
        latency=result["latency"],
        memory=memory_used,
        tokens=result["tokens"],
        speed=result["tokens_per_second"]
    )

    # -----------------------
    # Save Benchmark
    # -----------------------
    save_result({
        "Model": model_name,
        "Prompt": prompt,
        "Latency": result["latency"],
        "Memory_MB": memory_used,
        "Tokens": result["tokens"],
        "Tokens_Per_Second": result["tokens_per_second"]
    })

    chart_data = [
        {
            "Model": model_name,
            "Latency": result["latency"],
            "Memory": memory_used,
            "Tokens/sec": result["tokens_per_second"]
        }
    ]

    st.divider()

    st.header("📊 Benchmark Charts")

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            create_bar_chart(
                chart_data,
                "Model",
                "Latency",
                "Latency Comparison"
            ),
            width="stretch"
        )

    with col2:
        st.plotly_chart(
            create_bar_chart(
                chart_data,
                "Model",
                "Memory",
                "Memory Usage"
            ),
            width="stretch"
        )

    st.plotly_chart(
        create_bar_chart(
            chart_data,
            "Model",
            "Tokens/sec",
            "Generation Speed"
        ),
        width="stretch"
    )

# ----------------------------------------------------
# Benchmark History
# ----------------------------------------------------
st.divider()

st.header("📋 Benchmark History")

history = load_results()

if not history.empty:

    st.dataframe(
        history,
        width="stretch"
    )

    st.download_button(
        label="📥 Download Benchmark Results",
        data=history.to_csv(index=False),
        file_name="benchmark_results.csv",
        mime="text/csv"
    )

else:

    st.info("No benchmark results available yet.")

show_summary(history)

if st.button("🗑️ Clear Benchmark History"):

    import os

    if os.path.exists("benchmark_results/results.csv"):
        os.remove("benchmark_results/results.csv")

    st.rerun()

st.divider()

st.info(
    """
**Project:** LLM Benchmarking Dashboard

**Developed Using**
- Python
- Streamlit
- Hugging Face Transformers
- PyTorch
- Plotly

This dashboard benchmarks open-source Large Language Models
using latency, memory usage, and inference speed.
"""
)

st.caption(
    "Developed by Syed Faran Ali • LLM Benchmarking Dashboard • 2026"
)