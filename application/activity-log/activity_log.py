from collections import deque
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile


def record(path, message, *, lines=200, width=500, notify=None):
    if lines < 1 or width < 1:
        raise ValueError('Positive limits required')
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    history = deque(maxlen=lines)
    if path.exists():
        with path.open(encoding='utf8') as stream:
            history.extend(stream)
    stamp = datetime.now(timezone.utc).isoformat(timespec='seconds')
    line = stamp + ' ' + ' '.join(message.splitlines())[:width]
    history.append(line + '\n')
    with NamedTemporaryFile('w', encoding='utf8', dir=path.parent, delete=False) as out:
        out.writelines(history)
    Path(out.name).replace(path)
    if notify:
        notify(line)
    return line
