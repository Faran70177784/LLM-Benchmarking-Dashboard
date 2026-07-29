import torch.nn as nn

from transformer.attention import MultiHeadSelfAttention


class FeedForward(nn.Module):
    def __init__(self, d_model, hidden_dim):
        super().__init__()

        self.net = nn.Sequential(
            nn.Linear(d_model, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, d_model)
        )

    def forward(self, x):
        return self.net(x)


class DecoderBlock(nn.Module):
    def __init__(
        self,
        d_model=128,
        num_heads=8,
        hidden_dim=512,
        dropout=0.1
    ):
        super().__init__()

        self.attention = MultiHeadSelfAttention(d_model, num_heads)

        self.norm1 = nn.LayerNorm(d_model)

        self.norm2 = nn.LayerNorm(d_model)

        self.ffn = FeedForward(d_model, hidden_dim)

        self.dropout = nn.Dropout(dropout)

    def forward(self, x):

        attn_output = self.attention(x)

        x = self.norm1(x + self.dropout(attn_output))

        ffn_output = self.ffn(x)

        x = self.norm2(x + self.dropout(ffn_output))

        return x