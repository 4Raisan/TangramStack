import json
import re
import subprocess
import sys

PROBE = '''
import importlib.metadata as metadata
import json, sys
versions = {}
for name in json.load(sys.stdin):
    try:
        versions[name] = metadata.version(name)
    except metadata.PackageNotFoundError:
        versions[name] = None
print(json.dumps(versions))
'''


def versions(names, python=sys.executable, timeout=20):
    unique = list(dict.fromkeys(names))
    if not all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', name) for name in unique):
        raise ValueError('Pass package names only')
    result = subprocess.run([python, '-c', PROBE], input=json.dumps(unique),
                            text=True, capture_output=True, timeout=timeout, check=True)
    return json.loads(result.stdout)
