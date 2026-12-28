import csv


def write_usage(output, query, start, end, group):
    if start >= end:
        raise ValueError('Invalid time range')
    writer = csv.writer(output)
    writer.writerow(['label', 'download_bytes', 'upload_bytes'])
    count = 0
    for name, down, up in query(start, end, group):
        if any(type(value) is not int or value < 0 for value in (down, up)):
            raise ValueError('Expected nonnegative byte counts')
        label = str(name)
        if label.lstrip().startswith(('=', '+', '-', '@')) or label.startswith(('\t', '\r', '\n')):
            label = "'" + label
        writer.writerow([label, down, up])
        count += 1
    return count
