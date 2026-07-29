import torch

from transformer.attention import MultiHeadSelfAttention

d_model = 128
num_heads = 8

model = MultiHeadSelfAttention(d_model, num_heads)

x = torch.randn(2, 10, d_model)

output = model(x)

print("Output Shape:", output.shape)