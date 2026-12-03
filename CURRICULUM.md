# Complete curriculum starter library (36 weekly lab units)

The learning repository and the final research agent are separate projects. This index organizes the prewritten starter code. It is not a record that the learner has completed the courses, and each unit needs expanded instruction, mathematical derivation, experiments and review during study.

## Recommended order for the current learner

Continue the ongoing LLM lessons in 02-large-language-models first: 04-transformer, 06-mini-gpt (PyTorch prerequisites from week 07), 07-encoder-decoder, 08-finetuning, 09-inference. Week 14 covers Word2Vec; revisit the math and ML foundations and neural architectures afterward. Continue with generative models, reinforcement learning, RAG, agents, engineering, and independent research. Historical folders and logs are preserved.

| Week | Lab |
|---|---|
| 01 | [Python and NumPy](00-foundations/01-python-numpy/LESSON.md) |
| 02 | [Mathematics and optimization](00-foundations/02-math-optimization/LESSON.md) |
| 03 | [Regression](03-machine-learning/01-regression/LESSON.md) |
| 04 | [Classification](03-machine-learning/02-classification/LESSON.md) |
| 05 | [Clustering and reduction](03-machine-learning/03-clustering-reduction/LESSON.md) |
| 06 | [MLP](01-deep-learning/02-mlp-from-scratch/LESSON.md) |
| 07 | [PyTorch autograd](01-deep-learning/03-pytorch-autograd/LESSON.md) |
| 08 | [Optimizers](01-deep-learning/04-optimizers/LESSON.md) |
| 09 | [Generalization](01-deep-learning/05-generalization/LESSON.md) |
| 10 | [CNN](04-neural-architectures/01-cnn/LESSON.md) |
| 11 | [RNN/LSTM/GRU](04-neural-architectures/02-sequence-models/LESSON.md) |
| 12 | [Graph neural networks](04-neural-architectures/03-gnn/LESSON.md) |
| 13 | [Vision Transformer](04-neural-architectures/04-vision-transformer/LESSON.md) |
| 14 | [Word2Vec](02-large-language-models/05-word2vec/LESSON.md) |
| 15 | [Trainable Mini-GPT](02-large-language-models/06-mini-gpt/LESSON.md) |
| 16 | [Encoder and decoder](02-large-language-models/07-encoder-decoder/LESSON.md) |
| 17 | [Fine-tuning](02-large-language-models/08-finetuning/LESSON.md) |
| 18 | [Inference](02-large-language-models/09-inference/LESSON.md) |
| 19 | [VAE](05-generative-multimodal/01-vae/LESSON.md) |
| 20 | [GAN and diffusion](05-generative-multimodal/02-gan-diffusion/LESSON.md) |
| 21 | [Multimodal and audio](05-generative-multimodal/03-contrastive-audio/LESSON.md) |
| 22 | [MDP and Q-learning](06-reinforcement-learning/01-mdp-qlearning/LESSON.md) |
| 23 | [DQN](06-reinforcement-learning/02-dqn/LESSON.md) |
| 24 | [Policy gradient](06-reinforcement-learning/03-policy-gradient/LESSON.md) |
| 25 | [Indexing](07-rag-knowledge/01-indexing/LESSON.md) |
| 26 | [Hybrid search](07-rag-knowledge/02-hybrid-search/LESSON.md) |
| 27 | [Grounding](07-rag-knowledge/03-grounding/LESSON.md) |
| 28 | [Tool loop](08-agent-systems/01-tool-loop/LESSON.md) |
| 29 | [Planning and memory](08-agent-systems/02-planning-memory/LESSON.md) |
| 30 | [Multi-agent](08-agent-systems/03-multi-agent/LESSON.md) |
| 31 | [API](09-engineering/01-api/LESSON.md) |
| 32 | [Deployment](09-engineering/02-deployment/LESSON.md) |
| 33 | [Search evaluation](10-research-capstone/01-search-evaluation/LESSON.md) |
| 34 | [Citation evaluation](10-research-capstone/02-citation-evaluation/LESSON.md) |
| 35 | [Ablations](10-research-capstone/03-ablation/LESSON.md) |
| 36 | [Release evaluation](10-research-capstone/04-release-evaluation/LESSON.md) |

## Setup

Install only the dependencies needed for your current lab. For the full starter library use Python 3.12 and `pip install -r requirements-curriculum.txt`. PyTorch can be installed separately using its platform-specific CPU/GPU installation instructions. No remote model downloads or private data are necessary for these labs. The new labs have not yet been executed as a full suite. Run `python run_curriculum.py --list` or `python run_curriculum.py --week 15`.

## Scope

36 weekly units are a structured overview, not an exhaustive implementation of every modern algorithm. For instance, the GNN attention example is dot-product message passing rather than the original GAT additive scoring; the LoRA exercise is a toy linear classifier and DPO arithmetic example rather than real LLM fine-tuning; the multi-agent examples are deterministic workflows rather than live LLM agents. Advanced topics (real speech models, UMAP, QLoRA, RLHF, distributed training, Docker deployment, production security) require dedicated follow-up lessons and experiments. No tests or learner results are claimed before execution.

## Lesson format

Each LESSON.md includes Chinese explanations, English technical vocabulary, key equations, a reproducible run command, specific modification experiments, and assessment questions. Run `python run_curriculum.py --all` to actually execute all 36 scripts after installing dependencies. A successful script exit is not proof of scientific correctness or learning mastery.
