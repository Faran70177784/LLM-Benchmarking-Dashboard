from benchmark import benchmark
from models.inference import generate_response


def benchmark_model(model, tokenizer, prompt):
    result = benchmark(
        generate_response,
        model,
        tokenizer,
        prompt
    )

    return result