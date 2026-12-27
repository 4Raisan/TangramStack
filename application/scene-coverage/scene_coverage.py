def issues(scenes, sources):
    expected = set(sources)
    seen, covered = set(), set()
    problems = []
    for index, scene in enumerate(scenes):
        key = scene.get('id', '').strip()
        if not key or key in seen:
            problems.append(('invalid-id', index))
        seen.add(key)
        refs = scene.get('refs', [])
        if not refs:
            problems.append(('empty', index))
        for ref in refs:
            if ref not in expected:
                problems.append(('unknown', ref))
            covered.add(ref)
    problems.extend(('missing', ref) for ref in sorted(expected - covered))
    return problems
