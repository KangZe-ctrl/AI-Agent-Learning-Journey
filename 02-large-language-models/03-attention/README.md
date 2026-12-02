# Session 02 — Attention and Transformer

This module builds the central attention operations with NumPy before using a deep-learning framework.

## Learning goals

1. Understand why a token needs context, not only a static embedding.
2. Derive Query, Key and Value from the input representation.
3. Calculate scaled dot-product attention by matrix multiplication.
4. Explain why the score is divided by the square root of the key dimension.
5. Apply a causal mask so a GPT token cannot read future positions.
6. Understand multi-head attention and the role of positional information.
7. Distinguish trained projection parameters from input-dependent attention weights.

## Core equations

For an input representation matrix X:

    Q = X W_Q
    K = X W_K
    V = X W_V

The attention scores and weights are:

    S = Q K^T / sqrt(d_k)
    A = softmax(S + mask)
    O = A V

For self-attention, Q, K and V are projected from the same input X.

- Query: the representation used by the current position to seek relevant information.
- Key: the representation used by each position to be matched against a query.
- Value: the information content that is aggregated using the attention weights.

These are useful intuitions, not literal questions or labels stored in the model.

## Why divide by sqrt(d_k)?

If the components of Q and K have roughly zero mean and unit variance, their dot product is a sum of d_k terms. Its variance grows with d_k. Large scores can make softmax very peaked, leaving small gradients for many positions. Dividing by sqrt(d_k) keeps the score scale more controlled.

## Causal masking

GPT is autoregressive. Position t may use positions 0 through t, but it must not use positions after t while predicting the next token.

The lower-triangular causal mask therefore allows the diagonal and lower triangle, and blocks the upper triangle. In this implementation, True means allowed and False means blocked.

## Multi-head attention

Each head has its own Q, K and V projections. Heads can learn different patterns of information interaction. Their outputs are concatenated and passed through an output projection:

    MultiHead(Q, K, V) = Concat(head_1, ..., head_h) W_O

The code uses a compact single-sequence NumPy implementation to make tensor shapes visible.

## Positional information

Self-attention alone does not encode the order of tokens. A model therefore adds or otherwise incorporates positional information. This example adds sinusoidal positional encodings to randomly generated token vectors.

Modern LLMs may use other approaches, including learned positional embeddings or rotary positional embeddings (RoPE).

## Run from the repository root

    python 02-large-language-models/03-attention/01-self-attention/main.py

Run tests:

    python -m pytest 02-large-language-models/03-attention/01-self-attention/test_attention.py -q

The script prints tensor shapes and attention matrices. If Matplotlib is installed, it saves two heatmaps in the local outputs folder.

## What this code does not do

- It does not train Q, K, V or output projection matrices.
- It does not implement a complete Transformer block.
- It omits batching, dropout, residual connections, layer normalization and the feed-forward network.
- Its token vectors and projection matrices are randomly initialized; they are for understanding the forward pass, not semantic interpretation.

During actual training, the projection matrices are learned by backpropagation through a language-model loss. During ordinary inference, the trained matrices stay fixed while attention weights are recomputed for the current context.
