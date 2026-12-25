from pathlib import Path
import subprocess
import json


def verify(path, expected, probe='ffprobe', run=subprocess.run):
    if not expected:
        raise ValueError('Provide at least one expected stream')
    result = run([probe, '-v', 'error', '-of', 'json', '-show_streams',
                  str(Path(path).resolve())], capture_output=True,
                 text=True, check=True, timeout=30)
    streams = json.loads(result.stdout)['streams']
    for kind, fields in expected.items():
        if not any(s.get('codec_type') == kind and
                   not s.get('disposition', {}).get('attached_pic') and
                   all(k in s and s[k] == v for k, v in fields.items())
                   for s in streams):
            raise ValueError(f'No matching {kind} stream')
    return streams
