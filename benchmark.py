from utils.timer import Timer
from utils.memory import get_memory_usage


def benchmark(function, *args, **kwargs):
    memory_before = get_memory_usage()

    with Timer() as timer:
        result = function(*args, **kwargs)

    memory_after = get_memory_usage()

    return {
        "result": result,
        "time_seconds": round(timer.elapsed, 3),
        "memory_before_mb": round(memory_before, 2),
        "memory_after_mb": round(memory_after, 2),
        "memory_used_mb": round(memory_after - memory_before, 2),
    }