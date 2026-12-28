from calendar import month_abbr


def labels(weeks, right, width, gap=4):
    if width <= 0 or right < width or gap < 0:
        raise ValueError('Insufficient label space')
    starts = []
    for dates, x in weeks:
        dates = list(dates)
        first = next((day for day in dates if day.day == 1), None)
        if dates and (first or not starts):
            starts.append((x, month_abbr[(first or dates[0]).month]))
    result = []
    limit = right
    for x, name in reversed(starts):
        x = min(x, right - width)
        if 0 <= x and x + width <= limit:
            result.append((x, name))
            limit = x - gap
    return result[::-1]
