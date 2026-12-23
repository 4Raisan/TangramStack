import transfer_progress as api

progress = api.Progress({'video': 100, 'audio': None})
assert progress.update('video', 40) == (40, None)
assert progress.update('video', 50) == (50, None)
assert progress.update('audio', 10, finished=True) == (60, 110)
print('Passed')
