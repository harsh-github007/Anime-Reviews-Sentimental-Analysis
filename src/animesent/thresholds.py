"""Decision thresholds for review scores. Larger scores favour recommendation."""
from itertools import groupby
from math import isfinite, nextafter, inf


def best_cut(score, y):
    """Maximise balanced accuracy under score > cut, favouring stricter ties."""
    if len(score) != len(y) or set(y) != {0, 1}:
        raise ValueError("Threshold fitting requires aligned scores and both classes")
    if not all(isfinite(x) for x in score):
        raise ValueError("Scores must be finite")
    pairs = sorted(zip(map(float, score), y), reverse=True)
    positives = int(sum(y))
    negatives = len(y) - positives
    # Multiply balanced accuracy by 2 * positives * negatives for exact comparisons.
    tp, tn = 0, negatives
    maximum, cut = -1, None
    for value, rows in groupby(pairs, key=lambda pair: pair[0]):
        objective = tp * negatives + tn * positives
        if objective > maximum:
            maximum, cut = objective, value
        for _, label in rows:
            tp += int(label)
            tn -= int(1 - label)
    if tp * negatives > maximum:
        return nextafter(pairs[-1][0], -inf)
    return cut


def nested_predictions(texts, y, groups, splits, scores, inner_scores):
    """Fit a different cutoff for each outer holdout using only its training titles."""
    if len({len(a) for a in (texts, y, groups, scores)}) != 1:
        raise ValueError("Inputs must align")
    if not all(isfinite(x) and 0 <= x <= 1 for x in scores):
        raise ValueError("Invalid outer probability")
    predictions = [None] * len(y)
    fallback = 0
    for train, test in splits:
        titles = [groups[i] for i in train]
        if set(titles).intersection(groups[i] for i in test):
            raise ValueError("A title crosses the outer split")
        labels = [y[i] for i in train]
        inner = inner_scores([texts[i] for i in train], labels, titles)
        if inner is None:
            cut = 0.5
            fallback += 1
        else:
            cut = best_cut(inner, labels)
        for i in test:
            if predictions[i] is not None:
                raise ValueError("Duplicate held-out review")
            predictions[i] = int(scores[i] > cut)
    if None in predictions:
        raise ValueError("Missing held-out review")
    return predictions, fallback
