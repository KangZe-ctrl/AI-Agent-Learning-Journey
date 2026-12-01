# AI-Agent-Learning-Journey

A hands-on learning journey from deep learning fundamentals to large language models and autonomous AI agents.

This repository records implementations, experiments, paper notes, and independent projects. The goal is to understand the ideas by building them, testing them, and documenting what is learned.

## Learning roadmap

| Stage | Topics | Status |
|---|---|---|
| 1. Deep Learning Fundamentals | Neurons, loss functions, gradient descent, backpropagation, NumPy, PyTorch | In progress |
| 2. Large Language Models | Tokenization, embeddings, attention, Transformer, GPT | In progress |
| 3. AI Agent Fundamentals | Reasoning, planning, tool use, memory, feedback | Planned |
| 4. Agent Engineering | RAG, workflows, evaluation, reliable tool execution | Planned |
| 5. Advanced Topics | Reinforcement learning, multi-agent systems, self-improvement | Planned |
| 6. Independent Research | Research questions, hypotheses, experiments, analysis | Planned |

## Repository structure

```text
AI-Agent-Learning-Journey/
├── 01-deep-learning/
│   ├── 01-single-neuron-regression/
│   └── 02-mlp-from-scratch/
├── 02-large-language-models/
│   ├── 00-language-model/
│   ├── 01-tokenization/
│   └── 02-embedding/
├── learning-log/
├── resources/
├── requirements.txt
└── README.md
```

## Environment

Recommended: Python 3.12 (64-bit).

Create and activate a virtual environment:

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the first experiment:

```bash
python 01-deep-learning/01-single-neuron-regression/main.py
```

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

## Stage 02 — LLM foundations

[Current study tasks and examples](02-large-language-models/README.md) · [2026-12-01 learning log](learning-log/2026-12-01.md)

Stage 01 MLP and PyTorch practice remain pending while Stage 02 study begins.
