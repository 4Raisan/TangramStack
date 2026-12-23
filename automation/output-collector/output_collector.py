def collect(stream, limit, marker=b'\n[truncated]'):
    if not isinstance(limit, int) or limit < 0:
        raise ValueError('Invalid limit')
    kept = bytearray()
    cut = False
    while chunk := stream.read(65536):
        remaining = limit - len(kept)
        kept.extend(chunk[:remaining])
        if len(chunk) > remaining:
            cut = True
    return bytes(kept) + (marker if cut else b'')
