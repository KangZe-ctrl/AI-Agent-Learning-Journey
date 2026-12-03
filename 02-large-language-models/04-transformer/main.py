"""Educational causal Transformer forward pass (NumPy, no training)."""
import numpy as np


def softmax(x):
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def position_encoding(n, d):
    p = np.arange(n)[:, None]
    i = np.arange(d)[None, :]
    angles = p / 10000.0 ** (2 * (i // 2) / d)
    return np.where(i % 2 == 0, np.sin(angles), np.cos(angles))


class LayerNorm:
    def __init__(self, d, eps=1e-5):
        self.gamma = np.ones(d)
        self.beta = np.zeros(d)
        self.eps = eps

    def __call__(self, x):
        mean = x.mean(axis=-1, keepdims=True)
        var = x.var(axis=-1, keepdims=True)
        return self.gamma * (x - mean) / np.sqrt(var + self.eps) + self.beta


class Attention:
    def __init__(self, d, heads, rng):
        if d <= 0 or heads <= 0 or d % heads:
            raise ValueError('d must be positive and divisible by heads')
        self.d, self.heads = d, heads
        self.dk = d // heads
        self.wq, self.wk, self.wv, self.wo = [
            rng.normal(0, 1 / np.sqrt(d), (d, d)) for _ in range(4)
        ]

    def __call__(self, x):
        n = len(x)
        def split(w):
            return (x @ w).reshape(n, self.heads, self.dk).transpose(1, 0, 2)
        q, k, v = [split(w) for w in (self.wq, self.wk, self.wv)]
        scores = q @ k.swapaxes(-1, -2) / np.sqrt(self.dk)
        allowed = np.tril(np.ones((n, n), dtype=bool))
        a = softmax(np.where(allowed, scores, -np.inf))
        out = (a @ v).transpose(1, 0, 2).reshape(n, self.d) @ self.wo
        return out, a


def gelu(x):
    return 0.5 * x * (1 + np.tanh(np.sqrt(2 / np.pi) * (x + 0.044715 * x**3)))


class FFN:
    def __init__(self, d, hidden, rng):
        self.w1 = rng.normal(0, 1 / np.sqrt(d), (d, hidden))
        self.b1 = np.zeros(hidden)
        self.w2 = rng.normal(0, 1 / np.sqrt(hidden), (hidden, d))
        self.b2 = np.zeros(d)

    def __call__(self, x):
        return gelu(x @ self.w1 + self.b1) @ self.w2 + self.b2


class TransformerBlock:
    def __init__(self, d, heads, hidden, rng, pre_norm=True):
        self.norm1, self.norm2 = LayerNorm(d), LayerNorm(d)
        self.attn = Attention(d, heads, rng)
        self.ffn = FFN(d, hidden, rng)
        self.pre_norm = pre_norm

    def __call__(self, x):
        if self.pre_norm:
            a, weights = self.attn(self.norm1(x))
            h = x + a
            y = h + self.ffn(self.norm2(h))
        else:
            a, weights = self.attn(x)
            h = self.norm1(x + a)
            y = self.norm2(h + self.ffn(h))
        return y, weights


def main():
    rng = np.random.default_rng(42)
    vocab = ['The', 'cat', 'eats', 'fish', 'dog', '<EOS>']
    d = 8
    embedding = rng.normal(size=(len(vocab), d))
    ids = [0, 1, 2, 3]
    x = embedding[ids] + position_encoding(len(ids), d)
    block = TransformerBlock(d, 2, 32, rng)
    y, a = block(x)
    lm_head = rng.normal(0, 1 / np.sqrt(d), (d, len(vocab)))
    logits = LayerNorm(d)(y) @ lm_head
    p = softmax(logits[-1])
    print('Input tokens:', [vocab[i] for i in ids])
    print('X:', x.shape, 'Attention:', a.shape, 'Block output:', y.shape)
    print('Logits:', logits.shape)
    print('Head 0 attention:\n', a[0].round(3))
    print('Next-token probabilities:', dict(zip(vocab, p.round(4))))
    changed = embedding[[0, 4, 2, 3]] + position_encoding(len(ids), d)
    _, a2 = block(changed)
    print('Changed-token attention difference:', np.max(np.abs(a - a2)))
    print('Random parameters: no learned language ability or training.')


if __name__ == '__main__':
    main()
