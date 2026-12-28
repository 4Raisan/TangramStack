def process_pairs(first_text, second_text, operation):
    first = [int(token) for token in first_text.split()]
    second = [int(token) for token in second_text.split()]
    if len(first) != len(second):
        raise ValueError('Input lists must have equal length')
    return list(map(operation, first, second))
