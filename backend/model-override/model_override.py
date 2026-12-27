def model_for(task, overrides, default):
    selected = (overrides.get(task) or '').strip() or default.strip()
    if not selected:
        raise ValueError('No model configured for this task')
    return selected
