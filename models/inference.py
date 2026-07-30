import time
import torch


def generate_response(model, tokenizer, prompt, max_new_tokens=80):

    inputs = tokenizer(prompt, return_tensors="pt")

    start = time.perf_counter()

    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=0.7,
            do_sample=True
        )

    end = time.perf_counter()

    generated = outputs[0][inputs["input_ids"].shape[1]:]

    response = tokenizer.decode(
        generated,
        skip_special_tokens=True
    )

    tokens = len(generated)

    elapsed = end - start

    return {
        "response": response,
        "latency": round(elapsed, 2),
        "tokens": tokens,
        "tokens_per_second": round(tokens / elapsed, 2)
    }