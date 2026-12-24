from dataclasses import dataclass


@dataclass(frozen=True)
class Window:
    handle: int
    pid: int
    title: str
    visible: bool = True
    minimized: bool = False
    transparent: bool = False
    tool: bool = False


def candidates(windows, allowed_pids):
    allowed = set(allowed_pids)
    seen = set()
    for window in windows:
        if not window.handle or window.pid not in allowed or window.handle in seen:
            continue
        if not window.visible or window.minimized or window.transparent or window.tool:
            continue
        seen.add(window.handle)
        yield window
