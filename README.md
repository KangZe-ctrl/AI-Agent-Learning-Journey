# AI-Agent-Learning-Journey

A hands-on learning journey from deep learning fundamentals to large language models and autonomous AI agents.

This repository records implementations, experiments, paper notes, and independent projects. The goal is to understand the ideas by building them, testing them, and documenting what is learned.

## Course index

Start here: [36-week curriculum and lesson notes](CURRICULUM.md). Each unit has key formulas, a Python lab and a study checklist. The original structure below records the initial learning stages.

## Original learning roadmap

| Stage | Topics | Status |
|---|---|---|
| 1. Deep Learning Fundamentals | Neurons, loss functions, gradient descent, backpropagation, NumPy, PyTorch | In progress |
| 2. Large Language Models | Tokenization, embeddings, attention, Transformer, GPT | In progress |
| 3. AI Agent Fundamentals | Reasoning, planning, tool use, memory, feedback | Planned |
| 4. Agent Engineering | RAG, workflows, evaluation, reliable tool execution | Planned |
| 5. Advanced Topics | Reinforcement learning, multi-agent systems, self-improvement | Planned |
| 6. Independent Research | Research questions, hypotheses, experiments, analysis | Planned |

## Repository structure

    AI-Agent-Learning-Journey/
    ├── 01-deep-learning/
    │   ├── 01-single-neuron-regression/
    │   └── 02-mlp-from-scratch/
    ├── 02-large-language-models/
    │   ├── 00-language-model/
    │   ├── 01-tokenization/
    │   ├── 02-embedding/
    │   └── 03-attention/
    │       ├── README.md
    │       └── 01-self-attention/
    │           ├── main.py
    │           └── test_attention.py
    ├── learning-log/
    ├── resources/
    ├── requirements.txt
    └── README.md

## Environment

Recommended: Python 3.12 (64-bit).

Create and activate a virtual environment:

    py -3.12 -m venv .venv
    .venv\Scripts\activate
    python -m pip install --upgrade pip
    pip install -r requirements.txt

## Run experiments

Run commands from the repository root.

    python 01-deep-learning/01-single-neuron-regression/main.py
    python 02-large-language-models/00-language-model/main.py
    python 02-large-language-models/01-tokenization/main.py
    python 02-large-language-models/02-embedding/main.py
    python 02-large-language-models/03-attention/01-self-attention/main.py

Run attention tests:

    python -m pytest 02-large-language-models/03-attention/01-self-attention/test_attention.py -q

## Working principles

- Understand the mathematics before relying on a framework.
- Keep experiments reproducible and record random seeds.
- Explain what the code does; do not treat copied code as understanding.
- Record failed experiments and questions, not only successful results.
- Add references when using external material.

## Progress

- [x] Create the learning repository structure.
- [ ] Understand a single neuron and mean squared error.
- [ ] Implement gradient descent manually with NumPy.
- [ ] Build a multilayer perceptron from scratch.
- [ ] Reimplement the model with PyTorch and compare results.
- [x] Study next-token prediction, tokenization and embeddings.
- [x] Study the foundations of scaled dot-product attention and causal masking.
- [ ] Run and verify the attention implementation locally.
- [ ] Study a complete Transformer block and implement it.

## Stage 02 learning logs

- [2026-12-01 — LLM Foundations](learning-log/2026-12-01.md)
- [2026-12-02 — Attention and Transformer](learning-log/2026-12-02.md)

Stage 01 MLP and PyTorch practice remain pending while Stage 02 study proceeds.

## Expanded curriculum and Day 03

[Comprehensive AI learning roadmap](resources/comprehensive-roadmap.md) — academic research is the final capstone, not the limit of the curriculum.

- [2026-12-03 — Transformer Block](learning-log/2026-12-03.md)
- [NumPy Transformer Block and tests](02-large-language-models/04-transformer/README.md)


## Prewritten curriculum library

[36 weekly starter labs and course index](CURRICULUM.md) · [Expanded learning roadmap](resources/comprehensive-roadmap.md)

The code is prepared ahead of study; it is not evidence of learner completion. The final Academic Research Agent is intended for a separate repository. Historical directories and logs are retained.

    python run_curriculum.py --list
    python run_curriculum.py --week 15

Run the entire starter suite and inspect actual results: `python run_curriculum.py --all`.
