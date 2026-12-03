# Stage 02 — Large Language Models

## Session 01 — 2026-12-01: LLM Foundations

Review: neurons, hidden layers, activation functions, backpropagation, gradient descent and generalization.

Topics: next-token prediction, autoregressive generation, self-supervised learning, cross-entropy, temperature, tokenization, BPE and embeddings.

Run from the repository root:

    python 02-large-language-models/00-language-model/main.py
    python 02-large-language-models/01-tokenization/main.py
    python 02-large-language-models/02-embedding/main.py

| Experiment | Learning objective |
|---|---|
| 00-language-model | Next-token counts, probabilities, sampling, temperature and cross-entropy. |
| 01-tokenization | Frequent-pair merging and a simplified BPE tokenizer. |
| 02-embedding | Token IDs, embedding lookup, matrix shape and cosine similarity. |

## Session 02 — 2026-12-02: Attention and Transformer

Topics: Query, Key, Value, scaled dot-product attention, causal masking, multi-head attention and positional information.

Run from the repository root:

    python 02-large-language-models/03-attention/01-self-attention/main.py

Run tests:

    python -m pytest 02-large-language-models/03-attention/01-self-attention/test_attention.py -q

See the [Session 02 guide](03-attention/README.md) and [2026-12-02 learning log](../learning-log/2026-12-02.md).

## Session 01 follow-up tasks

- [ ] Run the three examples locally and record observations.
- [ ] Compare temperatures 0.5, 1.0 and 2.0.
- [ ] Change the BPE corpus or number of merges and explain the resulting segmentation.
- [ ] Change the embedding dimension and explain the matrix shape and parameter count.

## Session 02 practical tasks

- [ ] Run the attention implementation and inspect both attention matrices.
- [ ] Explain why future-token weights are zero under the causal mask.
- [ ] Run all tests and record the actual result.
- [ ] Change the number of attention heads and compare the shapes.

## Scope and limitations

The first language-model example is a count-based bigram model, not a neural LLM. The BPE example is simplified. The embedding table is randomly initialized and does not represent learned semantics.

The attention example is a NumPy forward-pass teaching implementation, not a complete or trained GPT. It omits batching, dropout, residual connections, layer normalization and the feed-forward network. Its projection matrices are randomly initialized and fixed during the demo.

Stage 01 MLP and PyTorch comparison remain pending.

## Session 03 — 2026-12-03: Transformer Block

[Guide and run commands](04-transformer/README.md) · [Learning log](../learning-log/2026-12-03.md).

NumPy forward pass with causal multi-head attention, FFN, residual connections, LayerNorm, Pre-Norm/Post-Norm and vocabulary projection. Five tests passed in a separate environment; learner execution pending.
