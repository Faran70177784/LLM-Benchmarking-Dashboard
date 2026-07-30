from models.loader import load_model
from models.inference import generate_response

MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

tokenizer, model = load_model(MODEL_NAME)

result = generate_response(
    model,
    tokenizer,
    "Explain Artificial Intelligence in one paragraph."
)

print(result)