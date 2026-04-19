from collections import defaultdict, Counter
import math

class NaiveBayes:

    def __init__(self):
        self.class_priors = {}
        self.word_counts = defaultdict(Counter)
        self.vocab = set()

    def train(self, docs, labels):
        total_docs = len(labels)
        label_counts = Counter(labels)

        for label in label_counts:
            self.class_priors[label] = math.log(label_counts[label] / total_docs)

        for doc, label in zip(docs, labels):
            self.word_counts[label].update(doc)
            self.vocab.update(doc)

    def predict(self, doc):
        scores = {}

        for label in self.class_priors:
            score = self.class_priors[label]

            total_words = sum(self.word_counts[label].values())

            for word in doc:
                count = self.word_counts[label][word]
                prob = (count + 1) / (total_words + len(self.vocab))
                score += math.log(prob)

            scores[label] = score

        return max(scores, key=scores.get)
