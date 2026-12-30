"""Adapted from the user's NLP final hidden-state extraction workflow.

Uses locally cached Qwen weights. No training or downloads are performed.
"""
from __future__ import annotations

import numpy as np

MODEL_ID = "Qwen/Qwen3-1.7B"


def load_encoder():
    import torch
    from transformers import AutoModel, AutoTokenizer

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dtype = torch.float16 if device.type == "cuda" else torch.float32
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, local_files_only=True)
    model = AutoModel.from_pretrained(
        MODEL_ID, dtype=dtype, local_files_only=True
    ).to(device).eval()
    return model, tokenizer, device


def extract_layers(model, tokenizer, device, texts, layers):
    """Mean-pool non-padding tokens at selected hidden-state indices."""
    import torch

    output = {layer: [] for layer in layers}
    with torch.inference_mode():
        for text in texts:
            batch = tokenizer(text, return_tensors="pt", truncation=True,
                              max_length=256).to(device)
            states = model(**batch, output_hidden_states=True,
                           use_cache=False).hidden_states
            mask = batch["attention_mask"].unsqueeze(-1)
            for layer in layers:
                pooled = (states[layer].float() * mask).sum(dim=1) / mask.sum(dim=1)
                output[layer].append(pooled[0].cpu().numpy())
    return {layer: np.stack(vectors) for layer, vectors in output.items()}
