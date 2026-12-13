"""Commit and push only a new teaching checklist to the tracked branch."""
from pathlib import Path
import re
import subprocess
import sys


def git(*args):
    return subprocess.run(['git',*args],check=True,text=True,stdout=subprocess.PIPE).stdout.strip()


def publish(file):
    root = Path.cwd().resolve()
    if file.is_symlink() or file.resolve().parent != root/'sessions'/'teaching':
        raise ValueError('Expected a checklist in this project')
    match = re.fullmatch(r'\d{4}-\d{2}-\d{2}-([\w-]+)\.md',file.name)
    if not match or not file.is_file():
        raise ValueError('Expected a dated teaching checklist')
    path = str(file.resolve().relative_to(root))
    if git('rev-parse','--is-inside-work-tree') != 'true':
        raise ValueError('No project repository')
    branch = git('symbolic-ref','--short','HEAD')
    remote = git('config','--get',f'branch.{branch}.remote')
    dest = git('config','--get',f'branch.{branch}.merge')
    if remote == '.' or not dest.startswith('refs/heads/'):
        raise ValueError('No external tracked branch')
    push_urls = git('remote','get-url','--push','--all',remote).splitlines()
    if push_urls != [git('remote','get-url',remote)]:
        raise ValueError('The push destination differs from the tracked source. Verify the destination.')
    tracked = git('rev-parse','--show-prefix') + path
    if git('-c','core.quotePath=false','status','--porcelain','--untracked-files=all','--',path) != '?? '+tracked:
        raise ValueError('Expected a new untracked checklist')
    head = git('rev-parse','HEAD')
    current = git('ls-remote','--exit-code','--refs',remote,dest).split()[0]
    if current != head:
        raise ValueError('Branch differs from its remote. Keep the checklist local to avoid publishing other changes.')
    git('add','--',path)
    git('commit','--only','-m',f'data(teaching): add {match[1]} teaching checklist','--',path)
    commit = git('rev-parse','HEAD')
    if git('rev-parse',commit+'^') != head or git('-c','core.quotePath=false','diff','--name-only',head,commit) != tracked:
        raise ValueError('Unexpected commit contents. No push.')
    git('push','--no-follow-tags',remote,commit+':'+dest)
    print('Published',path,commit)


if __name__=='__main__':
    try:
        publish(Path(sys.argv[1]))
    except (IndexError,OSError,ValueError,subprocess.CalledProcessError) as exc:
        sys.exit(f'Checklist remains local. {exc}')
