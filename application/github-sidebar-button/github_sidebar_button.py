import re
import webbrowser
from tkinter import ttk


def sidebar_button(parent, owner, repo, *, opener=webbrowser.open, factory=ttk.Button):
    if not re.fullmatch(r'[A-Za-z0-9-]+', owner):
        raise ValueError('Expected a GitHub owner')
    if repo in ('.', '..') or not re.fullmatch(r'[A-Za-z0-9_.-]+', repo):
        raise ValueError('Expected a repository name')
    url = f'https://github.com/{owner}/{repo}'
    button = factory(parent, text='★ Star on GitHub', command=lambda: opener(url))
    button.pack(fill='x', pady=3)
    return button
