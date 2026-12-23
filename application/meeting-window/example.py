import meeting_window as api

meeting = dict(title='Team meeting', process='Zoom.exe', visible=True, width=640, height=480)
windows = [meeting, dict(meeting, title='Zoom Chat'), dict(meeting, width=70)]
assert list(api.candidates(windows)) == [meeting]
print('Passed')
