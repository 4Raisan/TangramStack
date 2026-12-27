def read_events(lines, emit, limit=1_000_000):
    name, data, size = '', [], 0
    for line in lines:
        line = line.rstrip('\r\n')
        if not line:
            if data:
                emit(name or 'message', '\n'.join(data))
            name, data, size = '', [], 0
            continue
        size += len(line) + 1
        if size > limit:
            raise ValueError('Event exceeds character limit')
        field, _, value = line.partition(':')
        value = value.removeprefix(' ')
        if field == 'event':
            name = value
        elif field == 'data':
            data.append(value)
