def state(eligible, selected):
    scope = set(eligible)
    checked = scope.intersection(selected)
    return dict(checked=bool(scope) and scope == checked,
                indeterminate=bool(checked) and checked != scope,
                disabled=not scope)


def toggle(eligible, selected, checked):
    return set(selected).union(eligible) if checked else set(selected).difference(eligible)
