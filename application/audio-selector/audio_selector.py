from math import isfinite


def select_audio(formats, codecs=(), maximum=None):
    priorities = {codec: -i for i, codec in enumerate(codecs)}
    best = None
    score = None
    for item in formats:
        codec = item.get('acodec')
        if not codec or codec == 'none' or item.get('vcodec') != 'none':
            continue
        if item.get('has_drm') or (priorities and codec not in priorities):
            continue
        rate = item.get('abr')
        if type(rate) not in (int, float) or not isfinite(rate) or rate <= 0:
            continue
        if maximum is not None and rate > maximum:
            continue
        rank = (rate, priorities.get(codec, 0))
        if score is None or rank > score:
            best, score = item, rank
    return best
