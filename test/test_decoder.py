import torch

from transformer.decoder import DecoderBlock

decoder = DecoderBlock(
    d_model=128,
    num_heads=8,
    hidden_dim=512
)

x = torch.randn(2, 10, 128)

output = decoder(x)

print("Output Shape:", output.shape)