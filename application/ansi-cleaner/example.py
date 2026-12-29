import ansi_cleaner as api

assert api.clean('\x1b[31mFailed\x1b[0m\x1b[2K') == 'Failed'
assert api.clean('\x1b]8;;https://example.org\x07docs\x1b]8;;\x07') == 'docs'
assert api.clean('line one\nline two') == 'line one\nline two'
print('Passed')
