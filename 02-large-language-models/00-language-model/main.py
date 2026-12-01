from collections import Counter, defaultdict
import numpy as np

# A toy bigram model learns next-token frequencies from text.
corpus = ['the cat sleeps', 'the cat eats', 'the cat sleeps',
          'the dog runs', 'the dog eats']
counts = defaultdict(Counter)
for sentence in corpus:
    tokens = ['<BOS>'] + sentence.split() + ['<EOS>']
    for current, target in zip(tokens, tokens[1:]):
        counts[current][target] += 1

rng = np.random.default_rng(42)

def next_token(current, temperature=1.0):
    if temperature <= 0:
        raise ValueError('Temperature must be positive')
    words = list(counts[current])
    logits = np.log([counts[current][word] for word in words]) / temperature
    probabilities = np.exp(logits - logits.max())
    probabilities /= probabilities.sum()
    return words, probabilities

if __name__ == '__main__':
    for temperature in [0.5, 1.0, 2.0]:
        words, p = next_token('cat', temperature)
        loss = -np.log(p[words.index('sleeps')])
        print(f'T={temperature}: {dict(zip(words, p.round(4)))}; CE={loss:.4f}')

    current = '<BOS>'
    generated = []
    for _ in range(20):
        words, p = next_token(current)
        current = rng.choice(words, p=p)
        if current == '<EOS>':
            break
        generated.append(current)
    print('Generated:', ' '.join(generated))
