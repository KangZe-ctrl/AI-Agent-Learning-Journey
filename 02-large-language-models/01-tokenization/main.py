from collections import Counter


def merge_pair(tokens, pair):
    result = []
    i = 0
    while i < len(tokens):
        if i + 1 < len(tokens) and (tokens[i], tokens[i + 1]) == pair:
            result.append(tokens[i] + tokens[i + 1])
            i += 2
        else:
            result.append(tokens[i])
            i += 1
    return result


def train_bpe(corpus, num_merges=4):
    words = {word: list(word) for word in corpus}
    merges = []
    for step in range(num_merges):
        counts = Counter()
        for word, tokens in words.items():
            for pair in zip(tokens, tokens[1:]):
                counts[pair] += corpus[word]
        if not counts:
            break
        pair, frequency = counts.most_common(1)[0]
        merges.append(pair)
        words = {word: merge_pair(tokens, pair)
                 for word, tokens in words.items()}
        print(f'Step {step + 1}: {pair} -> {"".join(pair)}, count={frequency}')
        print(words)
    return merges


def encode(word, merges):
    tokens = list(word)
    for pair in merges:
        tokens = merge_pair(tokens, pair)
    return tokens


if __name__ == '__main__':
    corpus = {'low': 3, 'lower': 2, 'newest': 2}
    merges = train_bpe(corpus)
    for word in ['low', 'lower', 'newest', 'lowest']:
        print(word, '->', encode(word, merges))
