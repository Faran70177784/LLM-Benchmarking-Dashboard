import streamlit as st

from config import MODELS
from models.loader import load_model
from models.inference import generate_response
from utils.memory import get_memory_usage

from utils.save_results import save_result
from utils.load_results import load_results

from dashboard.metrics import show_metrics
from dashboard.charts import latency_chart


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="LLM Benchmarking Dashboard",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 LLM Benchmarking Dashboard")
st.write(
    "Compare open-source Large Language Models based on inference performance."
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Settings")

model_name = st.sidebar.selectbox(
    "Choose Model",
    list(MODELS.keys())
)

# -----------------------------
# Prompt
# -----------------------------
prompt = st.text_area(
    "Enter your prompt",
    "Explain Artificial Intelligence."
)

# -----------------------------
# Generate
# -----------------------------
if st.button("Generate"):

    with st.spinner("Loading model... Please wait."):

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

    st.success(f"Model Selected: {model_name}")

    st.subheader("Generated Response")

    st.write(result["response"])

    show_metrics(
        latency=result["latency"],
        memory=round(memory_after - memory_before, 2),
        tokens=result["tokens"],
        speed=result["tokens_per_second"]
    )

    save_result({

        "Model": model_name,

        "Prompt": prompt,

        "Latency": result["latency"],

        "Memory_MB": round(memory_after - memory_before, 2),

        "Tokens": result["tokens"],

        "Tokens_Per_Second": result["tokens_per_second"]

    })

    from utils.save_results import save_result

    save_result({
        "Model": model_name,
        "Prompt": prompt,
        "Latency": result["latency"],
        "Memory_MB": round(memory_after - memory_before, 2),
        "Tokens": result["tokens"],
        "Tokens_Per_Second": result["tokens_per_second"]
    })

    chart_data = [
        {
            "Model": model_name,
            "Latency": result["latency"]
        }
    ]

    st.plotly_chart(
        latency_chart(chart_data),
        width="stretch"
    )

    st.divider()

    st.header("📊 Benchmark History")

    history = load_results()

    if not history.empty:

        st.dataframe(
            history,
            width="stretch"
        )

    else:

        st.info("No benchmark results yet.")

    if not history.empty:

        csv = history.to_csv(index=False)

        st.download_button(

            "📥 Download Benchmark Results",

            csv,

            "benchmark_results.csv",

            "text/csv"

        )