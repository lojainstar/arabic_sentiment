from typing import List, Dict
from collections import defaultdict

class NGramModel:
    """
    Simple N-gram language model.
    """

    def __init__(self, n: int):
        self.n = n
        self.model = defaultdict(int)

    def train(self, tokens: List[str]) -> None:
        for i in range(len(tokens) - self.n + 1):
            ngram = tuple(tokens[i:i + self.n])
            self.model[ngram] += 1

    def get_probability(self, ngram: tuple) -> float:
        total = sum(self.model.values())
        return self.model[ngram] / total if total > 0 else 0.0
