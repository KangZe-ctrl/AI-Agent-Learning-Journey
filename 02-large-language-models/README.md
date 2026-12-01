# Stage 02 — Large Language Models

## Session 01 — 2026-12-01

Review: neurons, hidden layers, activation functions, backpropagation, gradient descent and generalization.

Today's topics: next-token prediction, autoregressive generation, self-supervised learning, cross-entropy, temperature, tokenization, BPE and embeddings.

Run from the repository root using the existing NumPy environment:

```bash
python 02-large-language-models/00-language-model/main.py
python 02-large-language-models/01-tokenization/main.py
python 02-large-language-models/02-embedding/main.py
```

| Experiment | Learning objective |
|---|---|
| 00-language-model | Learn next-token counts, normalize probabilities, sample text, compare temperature and cross-entropy. |
| 01-tokenization | Count and merge frequent adjacent symbols, then apply learned merges to a new word. |
| 02-embedding | Map tokens to IDs and vectors, inspect shapes and cosine similarity. |

## Tasks

- [ ] Explain how next-token labels are obtained from raw text.
- [ ] Run the three examples locally and record observations.
- [ ] Compare temperatures 0.5, 1.0 and 2.0.
- [ ] Change the BPE corpus or number of merges and explain the resulting segmentation.
- [ ] Change the embedding dimension from 3 to 8 and explain the new matrix shape and parameter count.
- [ ] Answer the five review questions in the learning log.

## Scope and limitations

The first example is a count-based bigram model, not a neural LLM; it conditions on only the previous token and does not handle unseen transitions. The BPE example is character-level and omits byte-level encoding, word-boundary markers and a complete unknown-token policy. The embedding table is randomly initialized and has not learned semantics. These are separate teaching examples, not yet an integrated GPT model.

Starter examples were AI-assisted and smoke-tested in a separate Python environment. Learner experiments and observations are still pending.

## Next session

Dot products, attention, Q/K/V, scaled dot-product attention and causal masking.
