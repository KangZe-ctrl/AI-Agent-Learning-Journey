import numpy as np

vocab = {'I': 0, 'love': 1, 'AI': 2, 'cat': 3, 'dog': 4}
rng = np.random.default_rng(42)
embedding_matrix = rng.normal(size=(len(vocab), 3))


def cosine_similarity(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


if __name__ == '__main__':
    sentence = 'I love AI'
    tokens = sentence.split()
    token_ids = [vocab[token] for token in tokens]
    embeddings = embedding_matrix[token_ids]
    print('Tokens:', tokens)
    print('Token IDs:', token_ids)
    print('Embedding matrix:\n', embedding_matrix)
    print('Input embeddings:\n', embeddings)
    print('Shape:', embeddings.shape)
    print('Parameters:', embedding_matrix.size)
    cat, dog = embedding_matrix[vocab['cat']], embedding_matrix[vocab['dog']]
    print('Random cat/dog cosine similarity:', cosine_similarity(cat, dog))
    print('Random embeddings do not establish semantic similarity.')
