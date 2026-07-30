# <p align="center">🤖 LLM Benchmarking Dashboard</p>

<p align="center">
  <img src="screenshots/banner.png" alt="LLM Benchmarking Dashboard Banner">
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-orange?logo=pytorch)
![Transformers](https://img.shields.io/badge/Hugging%20Face-Transformers-yellow)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-blueviolet?logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

# 📖 Overview

The **LLM Benchmarking Dashboard** is an interactive web application built with **Streamlit**, **PyTorch**, and **Hugging Face Transformers** to benchmark open-source Large Language Models (LLMs).

The dashboard enables users to:

- Compare model inference latency
- Measure memory usage
- Track generation speed (Tokens/sec)
- Save benchmark history
- Export benchmark results
- Visualize performance through interactive charts

This project demonstrates practical knowledge of **LLM inference**, **performance evaluation**, **AI model benchmarking**, and **data visualization**.

---

# ✨ Features

- 🤖 Benchmark open-source LLMs
- ⚡ Measure inference latency
- 💾 Monitor memory consumption
- 🚀 Calculate generation speed
- 📊 Interactive Plotly charts
- 📈 Benchmark history table
- 📥 Export results to CSV
- 💻 System information sidebar
- 🎨 Modern responsive Streamlit interface

---

# 🧠 Supported Models

- TinyLlama
- Qwen2.5
- SmolLM2

---

# 🛠️ Tech Stack

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python |
| Web Framework | Streamlit |
| Deep Learning | PyTorch |
| LLM Library | Hugging Face Transformers |
| Visualization | Plotly |
| Data Processing | Pandas |
| System Monitoring | psutil |
| Model Acceleration | Accelerate |

---

# 📂 Project Structure

```text
LLM-Benchmarking-Dashboard/
│
├── app.py
├── config.py
├── requirements.txt
├── styles.css
├── README.md
├── LICENSE
│
├── benchmark_results/
│
├── dashboard/
│   ├── charts.py
│   ├── comparison.py
│   └── metrics.py
│
├── models/
│   ├── inference.py
│   └── loader.py
│
├── transformer/
│
├── utils/
│   ├── load_results.py
│   ├── memory.py
│   ├── save_results.py
│   └── system_info.py
│
├── screenshots/
│
└── test/
```

---

# 📸 Screenshots

## Dashboard Home

![Dashboard Home](screenshots/dashboard_home.png)

---

## Loading Model

![Loading Model](screenshots/loading_model.png)

---

## Generated Response

![Generated Response](screenshots/generated_response.png)

---

## Benchmark Charts

![Benchmark Charts](screenshots/benchmark_charts.png)

---

## Benchmark History

![Benchmark History](screenshots/benchmark_history.png)

---

# ⚙️ Installation

## Clone Repository

```bash
git clone <YOUR_REPOSITORY_URL>
```

---

## Navigate to Project

```bash
cd LLM-Benchmarking-Dashboard
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 🚀 Usage

1. Launch the Streamlit application.
2. Select an LLM from the sidebar.
3. Enter a prompt.
4. Click **Generate**.
5. Review:
   - Generated response
   - Latency
   - Memory usage
   - Tokens generated
   - Generation speed
6. Analyze charts.
7. Export benchmark history as CSV.

---

# 📊 Metrics Measured

- Latency (Seconds)
- Memory Usage (MB)
- Generated Tokens
- Tokens Per Second

---

# 📈 Dashboard Components

- System Information
- Prompt Interface
- Model Loader
- Generated Response
- Performance Metrics
- Interactive Charts
- Benchmark History
- CSV Export

---

# 💡 Learning Outcomes

Through this project I learned:

- Loading open-source LLMs
- Hugging Face Transformers
- Streamlit dashboard development
- Performance benchmarking
- Memory monitoring
- Data visualization with Plotly
- Benchmark result management
- Interactive AI applications

---

# 🔮 Future Improvements

- Support additional LLMs
- GPU benchmarking
- Batch inference benchmarking
- Response quality evaluation
- Token cost estimation
- Dark/Light theme switch
- Authentication
- Docker deployment
- Cloud deployment
- Real-time benchmark comparison

---

# 🤝 Contributing

Contributions are welcome.

Feel free to:

- Fork the repository
- Create a feature branch
- Commit improvements
- Submit a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

See the **LICENSE** file for more information.

---

# 👨‍💻 Author

**Syed Faran Ali**

BS Robotics & Artificial Intelligence

University of Lahore

GitHub:
https://github.com/Faran70177784

---

# ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

It helps support future AI and open-source projects.

---

<p align="center">

**Built with ❤️ using Python, Streamlit, Hugging Face Transformers, and PyTorch**

</p>