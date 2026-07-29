import torch

from transformer.embeddings import TokenEmbedding
from transformer.positional_encoding import PositionalEncoding

vocab_size = 1000
d_model = 128

embedding = TokenEmbedding(vocab_size, d_model)
position = PositionalEncoding(d_model)

tokens = torch.randint(0, vocab_size, (2, 10))

x = embedding(tokens)

x = position(x)

print("Output Shape:", x.shape)