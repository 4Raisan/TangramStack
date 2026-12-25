import media_verifier as api

from types import SimpleNamespace

def run(args, **options):
    return SimpleNamespace(stdout='{"streams":[{"codec_type":"video","height":720}]}')

assert api.verify('clip.mp4', {'video': {'height': 720}}, run=run)
try:
    api.verify('clip.mp4', {'audio': {}}, run=run)
except ValueError:
    pass
else:
    raise AssertionError('Missing audio was accepted')
print('Passed')
