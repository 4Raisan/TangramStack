EXCLUDED = {
    'notification', 'zoom notification', 'zoom workplace', 'zoom', 'zoomptuishadow',
    'captionwindow', 'zoom chat', 'zoom team chat', 'chat', 'participants',
    'settings', 'zoom settings', 'zoom meeting chat', 'zoom webinar chat', 'zoom captions',
}


def candidates(windows, process='zoom.exe', excluded=EXCLUDED, minimum=(320, 200)):
    blocked = {title.casefold() for title in excluded}
    for window in windows:
        title = window['title'].strip().casefold()
        if window['process'].casefold() != process.casefold() or not window['visible']:
            continue
        if title and title not in blocked and window['width'] >= minimum[0] and window['height'] >= minimum[1]:
            yield window
