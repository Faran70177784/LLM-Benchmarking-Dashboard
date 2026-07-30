from transformers import AutoTokenizer, AutoModelForCausalLM
import torch


def load_model(model_name):
    """
    Load a Hugging Face causal language model and tokenizer.
    """

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
        device_map="auto" if torch.cuda.is_available() else None
    )

    return tokenizer, model