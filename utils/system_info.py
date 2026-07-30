import platform
import psutil


def get_system_info():
    return {
        "CPU": platform.processor(),
        "RAM (GB)": round(psutil.virtual_memory().total / (1024 ** 3), 2),
        "CPU Usage (%)": psutil.cpu_percent(interval=1),
        "RAM Usage (%)": psutil.virtual_memory().percent,
    }