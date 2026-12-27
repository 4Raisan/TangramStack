from enum import Enum


class ReleaseState(Enum):
    CHECKING = 'checking'
    CURRENT = 'current'
    AVAILABLE = 'available'
    FAILED = 'failed'


def render(button, state):
    if state is ReleaseState.AVAILABLE:
        button.pack(fill='x', pady=2)
    else:
        button.pack_forget()
