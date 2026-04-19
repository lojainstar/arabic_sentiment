from typing import List
from collections import defaultdict
import math

class NaiveBayesClassifier:
    """
    Simple Naive Bayes classifier for text classification.
    """

    def __init__(self):
        self.class_probs = defaultdict(float)
        self.word_counts = defaultdict(lambda: defaultdict(int))
        self.class_counts = defaultdict(int)

    def train(self, texts: List[List[str]], labels: List[str]) -> None:
        for tokens, label in zip(texts, labels):
            self.class_counts[label] += 1
            for word in tokens:
                self.word_counts[label][word] += 1

        total = sum(self.class_counts.values())
        for label in self.class_counts:
            self.class_probs[label] = self.class_counts[label] / total

    def predict(self, tokens: List[str]) -> str:
        scores = {}

        for label in self.class_probs:
            score = math.log(self.class_probs[label])
            for word in tokens:
                count = self.word_counts[label][word] + 1
                score += math.log(count)
            scores[label] = score

        return max(scores, key=scores.get)
