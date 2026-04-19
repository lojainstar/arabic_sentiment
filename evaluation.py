def accuracy(pred, gold):
    return sum(p == g for p, g in zip(pred, gold)) / len(gold)


def precision_recall_f1(pred, gold, pos="positive"):
    tp = sum((p == pos and g == pos) for p, g in zip(pred, gold))
    fp = sum((p == pos and g != pos) for p, g in zip(pred, gold))
    fn = sum((p != pos and g == pos) for p, g in zip(pred, gold))

    precision = tp / (tp + fp + 1e-9)
    recall = tp / (tp + fn + 1e-9)
    f1 = 2 * precision * recall / (precision + recall + 1e-9)

    return precision, recall, f1