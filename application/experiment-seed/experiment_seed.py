import random


def set_seed(seed, numpy=None, torch=None):
    if type(seed) is not int or not 0 <= seed < 2**32:
        raise ValueError('Expected a seed in the NumPy legacy seed range')
    random.seed(seed)
    applied = ['python']
    if numpy is not None:
        numpy.random.seed(seed)
        applied.append('numpy')
    if torch is not None:
        torch.manual_seed(seed)
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
        applied.append('torch')
    return applied
