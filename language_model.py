from collections import defaultdict, Counter
import math

class NgramModel:

    def __init__(self, n=2):
        self.n = n
        self.counts = defaultdict(Counter)
        self.context_counts = Counter()
        self.vocab = set()

    def train(self, sentences):
        for sent in sentences:
            sent = ["<s>"]*(self.n-1) + sent + ["</s>"]

            for i in range(len(sent)-self.n+1):
                context = tuple(sent[i:i+self.n-1])
                word = sent[i+self.n-1]

                self.counts[context][word] += 1
                self.context_counts[context] += 1
                self.vocab.add(word)

    def prob(self, context, word):
        return (self.counts[context][word] + 1) / (self.context_counts[context] + len(self.vocab))