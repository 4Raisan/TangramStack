import audio_selector as api

a = dict(acodec='opus', vcodec='none', abr=128)
b = dict(a, acodec='aac', abr=192)
items = [a, b, dict(a, vcodec='av1', abr=320)]
assert api.select_audio(items) == b
assert api.select_audio(items, maximum=160) == a
assert api.select_audio(items, ['flac']) is None
print('Passed')
