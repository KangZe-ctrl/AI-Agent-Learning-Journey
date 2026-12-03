"""Run one curriculum lab or list all. No implicit installation or network calls."""
import argparse
import subprocess
import sys
from pathlib import Path

LABS = [
    "00-foundations/01-python-numpy",
    "00-foundations/02-math-optimization",
    "03-machine-learning/01-regression",
    "03-machine-learning/02-classification",
    "03-machine-learning/03-clustering-reduction",
    "01-deep-learning/02-mlp-from-scratch",
    "01-deep-learning/03-pytorch-autograd",
    "01-deep-learning/04-optimizers",
    "01-deep-learning/05-generalization",
    "04-neural-architectures/01-cnn",
    "04-neural-architectures/02-sequence-models",
    "04-neural-architectures/03-gnn",
    "04-neural-architectures/04-vision-transformer",
    "02-large-language-models/05-word2vec",
    "02-large-language-models/06-mini-gpt",
    "02-large-language-models/07-encoder-decoder",
    "02-large-language-models/08-finetuning",
    "02-large-language-models/09-inference",
    "05-generative-multimodal/01-vae",
    "05-generative-multimodal/02-gan-diffusion",
    "05-generative-multimodal/03-contrastive-audio",
    "06-reinforcement-learning/01-mdp-qlearning",
    "06-reinforcement-learning/02-dqn",
    "06-reinforcement-learning/03-policy-gradient",
    "07-rag-knowledge/01-indexing",
    "07-rag-knowledge/02-hybrid-search",
    "07-rag-knowledge/03-grounding",
    "08-agent-systems/01-tool-loop",
    "08-agent-systems/02-planning-memory",
    "08-agent-systems/03-multi-agent",
    "09-engineering/01-api",
    "09-engineering/02-deployment",
    "10-research-capstone/01-search-evaluation",
    "10-research-capstone/02-citation-evaluation",
    "10-research-capstone/03-ablation",
    "10-research-capstone/04-release-evaluation"
]

def main():
    p=argparse.ArgumentParser()
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument("--list",action="store_true")
    group.add_argument("--week",type=int,choices=range(1,len(LABS)+1))
    args=p.parse_args()
    if args.list:
        for i,lab in enumerate(LABS,1): print(f"{i:02d} {lab}")
        return
    root=Path(__file__).resolve().parent
    script=root/LABS[args.week-1]/"main.py"
    raise SystemExit(subprocess.call([sys.executable,str(script)],cwd=root))

if __name__=="__main__":
    main()
