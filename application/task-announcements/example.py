import task_announcements as api

queue = api.Announcements(capacity=2)
queue.offer('old', 'done', 'Old result')
assert queue.offer('new', 'start', 'Starting')
assert not queue.offer('new', 'start', 'Duplicate')
assert queue.take('new') == 'Starting'
assert not queue.offer('new', 'start', 'Already delivered')
queue.clear()
for step in range(3):
    queue.offer('new', step, str(step))
assert queue.take('new') == '1'
assert queue.take('new') == '2'
assert queue.take('new') is None
print('Passed')
