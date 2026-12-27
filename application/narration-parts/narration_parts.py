def partition(sentences, pages):
    used = set()
    parts = []
    for references in pages:
        lines = []
        for index in references:
            if type(index) is not int or not 0 <= index < len(sentences):
                raise ValueError('Unknown sentence index')
            if index not in used:
                lines.append(sentences[index])
                used.add(index)
        parts.append(lines)
    if len(used) != len(sentences):
        raise ValueError('Unassigned narration')
    return parts
