from models.loader import load_model

MODEL_NAME = "microsoft/Phi-3-mini-4k-instruct"

tokenizer, model = load_model(MODEL_NAME)

print("Model Loaded Successfully!")
print(model.config.model_type)