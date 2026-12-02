"""NumPy implementation of scaled dot-product attention and multi-head self-attention.

Run from the repository root:
    python 02-large-language-models/03-attention/01-self-attention/main.py

This is an educational forward-pass implementation. Its projection matrices are
randomly initialized and fixed; it does not train a Transformer.
"""

from pathlib import Path

import numpy as np


def softmax(scores: np.ndarray, axis: int = -1) -> np.ndarray:
    """Numerically stable softmax."""
    scores = np.asarray(scores, dtype=float)
    shifted = scores - np.max(scores, axis=axis, keepdims=True)
    exponentials = np.exp(shifted)
    return exponentials / np.sum(exponentials, axis=axis, keepdims=True)


def sinusoidal_position_encoding(seq_len: int, d_model: int) -> np.ndarray:
    """Create the original sinusoidal positional encoding."""
    positions = np.arange(seq_len, dtype=float)[:, np.newaxis]
    dimensions = np.arange(0, d_model, 2, dtype=float)
    scales = np.exp(-np.log(10000.0) * dimensions / d_model)

    encoding = np.zeros((seq_len, d_model), dtype=float)
    encoding[:, 0::2] = np.sin(positions * scales)
    encoding[:, 1::2] = np.cos(
        positions * scales[: encoding[:, 1::2].shape[1]]
    )
    return encoding


def causal_mask(seq_len: int) -> np.ndarray:
    """Return a boolean mask: True means a query position may attend to a key.

    The lower-triangular mask allows each position to see itself and earlier
    positions, but blocks all future positions.
    """
    return np.tril(np.ones((seq_len, seq_len), dtype=bool))


def scaled_dot_product_attention(
    query: np.ndarray,
    key: np.ndarray,
    value: np.ndarray,
    mask: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Compute Attention(Q, K, V) = softmax(Q K^T / sqrt(d_k)) V.

    Expected shapes:
        query: (..., query_length, key_dimension)
        key:   (..., key_length, key_dimension)
        value: (..., key_length, value_dimension)
        mask:  broadcastable to (..., query_length, key_length);
               True keeps a position, False masks it.
    """
    query = np.asarray(query, dtype=float)
    key = np.asarray(key, dtype=float)
    value = np.asarray(value, dtype=float)

    if query.shape[-1] != key.shape[-1]:
        raise ValueError("Query and key must have the same final dimension.")
    if key.shape[-2] != value.shape[-2]:
        raise ValueError("Key and value must have the same sequence length.")

    key_dim = query.shape[-1]
    scores = np.matmul(query, np.swapaxes(key, -1, -2))
    scores = scores / np.sqrt(key_dim)

    if mask is not None:
        mask = np.asarray(mask, dtype=bool)
        scores = np.where(mask, scores, -1e9)

    attention_weights = softmax(scores, axis=-1)
    output = np.matmul(attention_weights, value)
    return output, attention_weights


class SelfAttention:
    """Single-head self-attention with learned-style linear projections.

    The matrices below are randomly initialized for demonstration. In a real
    Transformer, training updates W_q, W_k and W_v using backpropagation.
    During inference, the trained matrices are fixed.
    """

    def __init__(self, d_model: int, rng: np.random.Generator):
        scale = 1.0 / np.sqrt(d_model)
        self.W_q = rng.normal(0.0, scale, size=(d_model, d_model))
        self.W_k = rng.normal(0.0, scale, size=(d_model, d_model))
        self.W_v = rng.normal(0.0, scale, size=(d_model, d_model))

    def forward(
        self, x: np.ndarray, mask: np.ndarray | None = None
    ) -> tuple[np.ndarray, np.ndarray]:
        x = np.asarray(x, dtype=float)
        query = x @ self.W_q
        key = x @ self.W_k
        value = x @ self.W_v
        return scaled_dot_product_attention(query, key, value, mask)


class MultiHeadSelfAttention:
    """A compact multi-head self-attention implementation for one sequence."""

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        rng: np.random.Generator,
    ):
        if d_model % num_heads != 0:
            raise ValueError("d_model must be divisible by num_heads.")

        self.d_model = d_model
        self.num_heads = num_heads
        self.head_dim = d_model // num_heads

        scale = 1.0 / np.sqrt(d_model)
        self.W_q = rng.normal(0.0, scale, size=(d_model, d_model))
        self.W_k = rng.normal(0.0, scale, size=(d_model, d_model))
        self.W_v = rng.normal(0.0, scale, size=(d_model, d_model))
        self.W_o = rng.normal(0.0, scale, size=(d_model, d_model))

    def _split_heads(self, x: np.ndarray) -> np.ndarray:
        seq_len = x.shape[0]
        x = x.reshape(seq_len, self.num_heads, self.head_dim)
        return np.transpose(x, (1, 0, 2))

    def forward(
        self, x: np.ndarray, mask: np.ndarray | None = None
    ) -> tuple[np.ndarray, np.ndarray]:
        x = np.asarray(x, dtype=float)

        query = self._split_heads(x @ self.W_q)
        key = self._split_heads(x @ self.W_k)
        value = self._split_heads(x @ self.W_v)

        head_outputs, attention_weights = scaled_dot_product_attention(
            query, key, value, mask
        )

        seq_len = x.shape[0]
        concatenated = np.transpose(head_outputs, (1, 0, 2)).reshape(
            seq_len, self.d_model
        )
        output = concatenated @ self.W_o
        return output, attention_weights


def save_attention_heatmaps(
    unrestricted_weights: np.ndarray,
    causal_weights: np.ndarray,
    tokens: list[str],
    output_dir: Path,
) -> None:
    """Save two attention maps. Matplotlib is only needed for this optional step."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed; skipping attention heatmaps.")
        return

    output_dir.mkdir(parents=True, exist_ok=True)

    for name, weights, title in [
        ("attention_unmasked.png", unrestricted_weights, "Self-Attention (unmasked)"),
        ("attention_causal.png", causal_weights, "Causal Self-Attention"),
    ]:
        fig, ax = plt.subplots(figsize=(6, 5))
        image = ax.imshow(weights, cmap="Blues", vmin=0.0, vmax=1.0)
        ax.set_xticks(range(len(tokens)), labels=tokens)
        ax.set_yticks(range(len(tokens)), labels=tokens)
        ax.set_xlabel("Key / information source")
        ax.set_ylabel("Query / current token")
        ax.set_title(title)
        fig.colorbar(image, ax=ax, label="Attention weight")
        fig.tight_layout()
        fig.savefig(output_dir / name, dpi=160)
        plt.close(fig)
        print(f"Saved: {output_dir / name}")


def main() -> None:
    tokens = ["The", "cat", "eats", "fish"]
    d_model = 8
    rng = np.random.default_rng(42)

    # A random embedding table is used only to demonstrate tensor flow.
    # It is not a trained semantic embedding table.
    token_embeddings = rng.normal(size=(len(tokens), d_model))
    position_embeddings = sinusoidal_position_encoding(len(tokens), d_model)
    x = token_embeddings + position_embeddings

    print("=" * 68)
    print("NUMPY SELF-ATTENTION: FROM Q, K, V TO CONTEXTUAL REPRESENTATIONS")
    print("=" * 68)
    print("Tokens:", tokens)
    print("Token embedding shape:", token_embeddings.shape)
    print("Position encoding shape:", position_embeddings.shape)
    print("Transformer input X shape:", x.shape)

    single_head = SelfAttention(d_model=d_model, rng=rng)

    unrestricted_output, unrestricted_weights = single_head.forward(x)
    print("\n[1] Unmasked self-attention")
    print("Attention matrix shape:", unrestricted_weights.shape)
    print("Each query row sums to:", unrestricted_weights.sum(axis=-1).round(4))
    print("Output shape:", unrestricted_output.shape)
    print("Attention weights:\n", unrestricted_weights.round(3))

    mask = causal_mask(len(tokens))
    causal_output, causal_weights = single_head.forward(x, mask=mask)
    print("\n[2] Causal self-attention")
    print("Causal mask (1 = allowed, 0 = blocked):\n", mask.astype(int))
    print("Causal attention weights:\n", causal_weights.round(3))
    print("Future-token weights should be zero.")
    print("Output shape:", causal_output.shape)

    multi_head = MultiHeadSelfAttention(
        d_model=d_model,
        num_heads=2,
        rng=rng,
    )
    multi_output, multi_weights = multi_head.forward(x, mask=mask)
    print("\n[3] Multi-head self-attention")
    print("Number of heads:", multi_head.num_heads)
    print("Head dimension:", multi_head.head_dim)
    print("Attention weights shape (heads, query, key):", multi_weights.shape)
    print("Combined output shape:", multi_output.shape)

    output_dir = Path(__file__).resolve().parent / "outputs"
    save_attention_heatmaps(
        unrestricted_weights,
        causal_weights,
        tokens,
        output_dir,
    )

    print("\n[4] Key interpretation")
    print("- W_q, W_k, W_v and W_o are model parameters.")
    print("- Attention matrices are computed from the current input.")
    print("- A causal mask prevents a token from reading future tokens.")
    print("- This demo performs a forward pass; it does not train the matrices.")
    print("\nDone.")


if __name__ == "__main__":
    main()
