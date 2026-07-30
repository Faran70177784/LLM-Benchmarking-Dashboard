import time
import torch


def generate_response(model, tokenizer, prompt, max_new_tokens=80):
    """
    Generate a response from the selected language model and
    return useful benchmarking metrics.
    """

    # Tokenize input
    inputs = tokenizer(prompt, return_tensors="pt")

    # Move tensors to the model device (CPU or GPU)
    device = next(model.parameters()).device
    inputs = {k: v.to(device) for k, v in inputs.items()}

    start = time.perf_counter()

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            max_length=None,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
            repetition_penalty=1.1,
            pad_token_id=tokenizer.eos_token_id,
            eos_token_id=tokenizer.eos_token_id,
        )

    end = time.perf_counter()

    # Extract only newly generated tokens
    generated_tokens = outputs[0][inputs["input_ids"].shape[1]:]

    response = tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    ).strip()

    token_count = len(generated_tokens)
    latency = end - start

    return {
        "response": response,
        "latency": round(latency, 2),
        "tokens": token_count,
        "tokens_per_second": round(
            token_count / latency, 2
        ) if latency > 0 else 0
    }