import codecs
from html.parser import HTMLParser
import re


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.label = None
        self.names = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.label = []

    def handle_data(self, text):
        if self.label is not None:
            self.label.append(text)

    def handle_endtag(self, tag):
        if tag == 'a' and self.label is not None:
            name = ''.join(self.label).strip()
            if re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]*', name):
                self.names.append(name)
            self.label = None


def projects(stream, chunk=65536, budget=128 * 1024 * 1024):
    if chunk < 1 or budget < 1:
        raise ValueError('Positive limits required')
    decoder = codecs.getincrementaldecoder('utf-8')()
    parser = Links()
    while True:
        block = stream.read(min(chunk, budget + 1))
        budget -= len(block)
        if budget < 0:
            raise ValueError('Index exceeds budget')
        parser.feed(decoder.decode(block, final=not block))
        if not block:
            parser.close()
        yield from parser.names
        parser.names.clear()
        if not block:
            break
