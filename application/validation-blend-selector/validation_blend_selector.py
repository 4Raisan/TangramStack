def select_weights(labels, first, second, weights=None, threshold=0.5):
    labels, first, second = list(labels), list(first), list(second)
    weights = list(weights) if weights is not None else [i / 10 for i in range(11)]
    if not labels or len(labels) != len(first) or len(first) != len(second):
        raise ValueError('Expected three equal nonempty validation sequences')
    if any(label not in (0, 1) for label in labels):
        raise ValueError('Expected binary labels')
    if not weights or any(not 0 <= x <= 1 for x in [*first, *second, *weights, threshold]):
        raise ValueError('Use probabilities and weights from zero through one')

    table = []
    for weight in weights:
        predictions = [int(weight * a + (1 - weight) * b >= threshold)
                       for a, b in zip(first, second)]
        accuracy = sum(a == b for a, b in zip(labels, predictions)) / len(labels)
        f1 = {}
        for target in set(labels) | set(predictions):
            matches = sum(a == b == target for a, b in zip(labels, predictions))
            f1[target] = 2 * matches / (labels.count(target) + predictions.count(target))
        table.append(dict(weight=weight, macro_f1=sum(f1.values()) / len(f1),
                          accuracy=accuracy, positive_f1=f1.get(1, 0)))
    best = max(table, key=lambda row: (row['macro_f1'], row['accuracy'],
                                      row['positive_f1'], -abs(row['weight'] - 0.5)))
    return best, table
