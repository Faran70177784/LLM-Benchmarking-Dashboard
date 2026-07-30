import time
import torch


def generate_response(model, tokenizer, prompt, max_new_tokens=100):
    inputs = tokenizer(prompt, return_tensors="pt")

    if torch.cuda.is_available():
        inputs = {k: v.to(model.device) for k, v in inputs.items()}

    start = time.perf_counter()

    outputs = model.generate(
        **inputs,
        max_new_tokens=max_new_tokens,
        do_sample=False
    )

    end = time.perf_counter()

    response = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    generated_tokens = outputs.shape[1] - inputs["input_ids"].shape[1]

    elapsed = end - start

    return {
        "response": response,
        "tokens_generated": generated_tokens,
        "latency_seconds": round(elapsed, 3),
        "tokens_per_second": round(
            generated_tokens / elapsed, 2
        ) if elapsed > 0 else 0
    }