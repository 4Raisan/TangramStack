import transcript_choice as api

files = ['other.txt', 'notes.txt', 'a/_chat.txt']
assert api.choose(files, 'notes.zip') == files[2]
assert api.choose(files, 'notes.zip', files[0]) == files[0]
assert api.choose(files[:2], 'notes.zip') == files[1]
assert api.choose([], 'notes.zip') is None
print('Passed')
