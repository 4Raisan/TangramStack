from pathlib import Path
import subprocess


def commit_assets(repo, files, message, push=False):
    root = Path(repo).resolve()

    def git(*args):
        return subprocess.check_output(['git', '--literal-pathspecs', *args], cwd=root)

    if Path(git('rev-parse', '--show-toplevel').decode().strip()).resolve() != root:
        raise ValueError('Use the repository root')
    if git('diff', '--cached', '--name-only'):
        raise RuntimeError('Index already contains changes')
    paths = []
    for name in files:
        path = root / name
        if not path.is_file() or path.is_symlink() or path.resolve() != path:
            raise ValueError('Expected a regular file')
        paths.append(path.relative_to(root).as_posix())
    if not paths:
        return None
    git('add', '--', *paths)
    if not git('diff', '--cached', '--name-only'):
        return None
    git('commit', '-m', message, '--', *paths)
    if push:
        git('push')
    return git('rev-parse', 'HEAD').decode().strip()
