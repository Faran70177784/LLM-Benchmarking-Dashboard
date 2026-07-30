import time
from benchmark import benchmark


def sample_task():
    time.sleep(2)
    return "Benchmark Successful"


results = benchmark(sample_task)

print(results)