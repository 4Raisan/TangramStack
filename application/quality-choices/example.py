import quality_choices as api

streams = [dict(vcodec='av1', acodec='none', height=h) for h in (720, 720, 1080)]
streams.append(dict(vcodec='h264', acodec='aac', height=480))
assert api.heights(streams) == [1080, 720]
assert api.heights(streams, lambda s: s['vcodec'] == 'h264') == [480]
print('Passed')
