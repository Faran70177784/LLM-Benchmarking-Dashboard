from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import streamlit as st

_loaded_models = {}

@st.cache_resource
def load_model(model_name):
    if model_name in _loaded_models:
        return _loaded_models[model_name]

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        dtype=torch.float32,
        device_map=None
    )

    model.eval()

    _loaded_models[model_name] = (tokenizer, model)

    return tokenizer, model