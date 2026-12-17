"""Preflight Git reads before switching managed HTTPS origins to SSH."""
from pathlib import Path
import subprocess
import sys


def candidate(name, gitdir):
    if not gitdir.is_dir() or gitdir.resolve() != gitdir:
        return None
    git = ['git', f'--git-dir={gitdir}']
    local = git + ['config', '--local']
    https = f'https://github.com/crlxs/{name}'
    target = f'git@github.com:crlxs/{name}.git'

    def urls(key, scope):
        result = subprocess.run(scope + ['--null', '--get-all', key], stdout=subprocess.PIPE)
        if result.returncode not in (0, 1):
            result.check_returncode()
        return result.stdout.decode().split('\0')[:-1]

    fetch = urls('remote.origin.url', local)
    push = urls('remote.origin.pushurl', local)
    if fetch not in ([https], [https + '.git']) or push not in ([], [target]):
        return None
    # Reject additional origins from includes, worktree or global config.
    for key, expected in [('remote.origin.url', fetch), ('remote.origin.pushurl', push)]:
        if urls(key, git + ['config']) != expected:
            return None
    # Leave matching URL rewrites alone, even if they only affect pushes.
    rules = subprocess.run(git + ['config', '--null', '--get-regexp', r'^url\..*\.(push)?insteadof$'],
                           stdout=subprocess.PIPE)
    if rules.returncode not in (0, 1):
        rules.check_returncode()
    for rule in rules.stdout.decode().split('\0')[:-1]:
        prefix = rule.partition('\n')[2]
        if fetch[0].startswith(prefix) or target.startswith(prefix):
            return None
    subprocess.run(git + ['ls-remote', '--exit-code', target, 'HEAD'], check=True,
                   stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, timeout=30)
    return local, target, push


if __name__ == '__main__':
    rice, dotfiles, src, *tools = sys.argv[1:]
    repos = {'rice': Path(rice) / '.git', 'dotfiles': Path(dotfiles)}
    repos.update({tool: Path(src) / tool / '.git' for tool in tools})
    changes = {name: candidate(name, path) for name, path in repos.items()}
    for name, change in changes.items():
        if change:
            config, target, push = change
            subprocess.run(config + ['remote.origin.url', target], check=True)
            if push:
                subprocess.run(config + ['--unset', 'remote.origin.pushurl'], check=True)
            print(f'CHANGED: {name}')
