from dataclasses import dataclass, field


@dataclass
class Usage:
    label: str
    received: int = 0
    sent: int = 0
    sources: set = field(default_factory=set)

    @property
    def total(self):
        return self.received + self.sent


def aggregate(rows, identify, minimum=0):
    groups = {}
    for source, received, sent in rows:
        if received < 0 or sent < 0:
            raise ValueError('Byte counts must be nonnegative')
        key, label = identify(source)
        if key not in groups:
            groups[key] = Usage(label)
        group = groups[key]
        group.received += received
        group.sent += sent
        group.sources.add(source)
    visible = (group for group in groups.values() if group.total >= minimum)
    return sorted(visible, key=lambda item: (-item.total, item.label))
