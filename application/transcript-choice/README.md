<h1><img src="assets/banner.svg" width="100%" alt="Transcript Selection Policy"></h1>

Rank candidate text files using a saved choice, conventional filenames and the archive name.

![Archive → Preference → Ranking → Reader](assets/architecture.svg)

## Use in your project

Copy [transcript_choice.py](transcript_choice.py) into your project. Pass only validated transcript paths. A saved full path wins, followed by a conventional filename and the archive stem. Ties preserve input order.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import transcript_choice as api

files = ['other.txt', 'notes.txt', 'a/_chat.txt']
assert api.choose(files, 'notes.zip') == files[2]
assert api.choose(files, 'notes.zip', files[0]) == files[0]
assert api.choose(files[:2], 'notes.zip') == files[1]
assert api.choose([], 'notes.zip') is None
print('Passed')
```

## Source

Adapted from Vision · `archive.js` line 86 by Rashen Anupama (4Raisan). Inventory T274 · [MIT license](../../LICENSE).
