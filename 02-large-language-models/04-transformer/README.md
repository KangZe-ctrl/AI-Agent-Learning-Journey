# Session 03 — Transformer Block
2026-12-03

## Learning objectives
- Understand position-wise FFN, GELU, residual connections and LayerNorm.
- Compare Pre-Norm and Post-Norm using the same block parameters.
- Combine causal multi-head self-attention, FFN and normalization.
- Project hidden states to vocabulary logits and next-token probabilities.

## Equations (row-vector convention)
    FFN(X) = GELU(X W1 + b1) W2 + b2
    LN(x) = gamma * (x - mean(x)) / sqrt(var(x) + eps) + beta

Pre-Norm:
    H = X + Attention(LN1(X))
    Y = H + FFN(LN2(H))
Post-Norm:
    H = LN1(X + Attention(X))
    Y = LN2(H + FFN(H))

The normalization statistics are calculated across features separately for each token. Gamma and beta are trainable parameters in a real model.

## Run from repository root
    python 02-large-language-models/04-transformer/main.py
    python -m pytest 02-large-language-models/04-transformer/test_transformer.py -q

## Reference run in a separate Python environment
Input (4, 8); attention (2, 4, 4); block output (4, 8); logits (4, 6).
Changing cat to dog through a fixed embedding lookup changed the attention matrix (maximum absolute difference about 0.427).
Five tests passed: LayerNorm, shapes and mask, future invariance, identity residual, position encoding and stable softmax.

## Exercises
- Change the number of heads from 2 to 4 and predict tensor shapes.
- Switch pre_norm=False and compare outputs without changing the random seed.
- Set the attention output projection and FFN second matrix to zero; explain the identity test for Pre-Norm.
- Replace a token ID, keeping the embedding table and block parameters unchanged.
- Explain why the random next-token probabilities are not meaningful language predictions.

## Scope
This is an educational single-sequence forward pass using random weights and a tiny manually specified vocabulary. It does not train a model, implement batching, dropout or KV caching. No GPU or additional dependencies are needed. Local learner results are not yet verified.

## Reading
A. Vaswani et al., Attention Is All You Need (2017), https://arxiv.org/abs/1706.03762
J. L. Ba, J. R. Kiros and G. E. Hinton, Layer Normalization (2016), https://arxiv.org/abs/1607.06450
