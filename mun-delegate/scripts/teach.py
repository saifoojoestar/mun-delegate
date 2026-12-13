"""Find Claude conversations and maintain a single local teaching checklist."""
import argparse
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unicodedata
from datetime import datetime

GROUPS = ('The Problem', 'The Solution', 'Broader Context')
BOX = re.compile(r'^- \[([ xX])\] (.+)$', re.M)
COUNT = re.compile(r'^## Progress: [0-9]+/[0-9]+ concepts confirmed$', re.M)
STAMP = re.compile(r'^\*Last updated: [^\n]+\*$', re.M)


def now():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def single(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Expected a nonempty string')
    return ' '.join(value.split())


def turns(path):
    with path.open(encoding='utf-8') as src:
        for line in src:
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(row, dict) or row.get('isMeta') or row.get('isSidechain'):
                continue
            msg = row.get('message', row)
            if not isinstance(msg, dict):
                continue
            role = msg.get('role', row.get('type'))
            if role not in ('user', 'assistant') or row.get('type',role) not in ('user','assistant','message'):
                continue
            content = msg.get('content')
            if isinstance(content, list):
                content = '\n'.join(b['text'] for b in content if isinstance(b,dict)
                                    and b.get('type') == 'text' and isinstance(b.get('text'),str))
            if not isinstance(content, str):
                continue
            text = re.sub(r'<(system-reminder|local-command-stdout|local-command-stderr|command-message|command-name|command-args|environment_context|ide_opened_file|ide_selection)\b[^>]*>.*?</\1>',
                          '', content, flags=re.S).strip()
            if text and text != '[Request interrupted by user]':
                yield role, text


def discover(root, query):
    if not root.is_dir():
        raise ValueError('No Claude session directory. Ask for a Markdown or JSONL file.')
    words = query.casefold().split()
    candidates = []
    for f in root.rglob('*.jsonl'):
        if f.is_symlink() or 'subagents' in f.parts or f.name.startswith('agent-'):
            continue
        try:
            candidates.append((f.stat().st_mtime, f))
        except OSError:
            continue
    count = 0
    for modified, f in sorted(candidates, reverse=True):
        missing = set(words)
        first = match = ''
        try:
            for role, text in turns(f):
                if role == 'user' and not first:
                    first = text
                if missing:
                    found = {k for k in missing if k in text.casefold()}
                    if found and not match:
                        match = text
                    missing -= found
                if first and not missing:
                    break
        except (OSError, UnicodeError):
            continue
        if not first or missing:
            continue
        print(json.dumps(dict(date=datetime.fromtimestamp(modified).astimezone().isoformat(timespec='seconds'),
                              file=str(f), preview=single(match or first)[:180]), ensure_ascii=False))
        count += 1
        if count == (3 if words else 10):
            break
    if not count:
        print('No matching sessions.')


def checklist(text):
    boxes = list(BOX.finditer(text))
    if not boxes or len(COUNT.findall(text)) != 1 or len(STAMP.findall(text)) != 1:
        raise ValueError('Invalid checklist, inspect it before continuing')
    return boxes, sum(b[1].lower() == 'x' for b in boxes)


def create(spec):
    title = single(spec['title'])
    source = single(spec['source'])
    slug = unicodedata.normalize('NFKC',single(spec.get('slug',title))).casefold()
    slug = re.sub(r'[^\w]+','-',slug).strip('_-')[:64].strip('_-') or 'session'
    when = now()
    metadata = {'mode':'teaching' if 'student' in spec else 'solo'}
    if 'student' in spec:
        metadata['student'] = single(spec['student'])
    metadata.update(source=source, started=when[:10])
    rows = []
    seen = set()
    for k in GROUPS:
        items = spec[k]
        if not isinstance(items,list) or not items:
            raise ValueError('Provide a nonempty list for '+k)
        rows.extend(['','### '+k])
        for item in items:
            item = single(item)
            if item.casefold() in seen:
                raise ValueError('Duplicate concept: '+item)
            seen.add(item.casefold())
            rows.append('- [ ] '+item)
    head = ['---']+[k+': '+json.dumps(v,ensure_ascii=False) for k,v in metadata.items()]
    lines = head+['---','','# Teaching: '+title,'',f'## Progress: 0/{len(seen)} concepts confirmed']
    text = '\n'.join(lines+rows+['','---',f'*Last updated: {when}*',''])
    base = Path.cwd() / 'sessions' / 'teaching'
    if not base.resolve().is_relative_to(Path.cwd().resolve()):
        raise ValueError('Teaching directory points outside this project')
    base.mkdir(parents=True,exist_ok=True)
    file = base / f'{when[:10]}-{slug}.md'
    with file.open('x',encoding='utf-8') as dst:
        dst.write(text)
    print(file)


def update(file, number, covered, understood):
    if file.is_symlink() or file.suffix.lower() != '.md':
        raise ValueError('Expected a regular Markdown checklist')
    raw = file.read_text(encoding='utf-8')
    boxes, done = checklist(raw)
    if number is None:
        print(raw)
        print(f'Counted {done}/{len(boxes)} confirmed')
        return
    if re.search(r'^mode: "?teaching"?$',raw,re.M) and not (covered and understood):
        raise ValueError('Teaching mode requires confirmation of both coverage and understanding')
    if not 1 <= number <= len(boxes):
        raise ValueError('Concept index out of range')
    box = boxes[number-1]
    if box[1] != ' ':
        raise ValueError('Already confirmed. Reread the checklist.')
    text = raw[:box.start(1)]+'x'+raw[box.end(1):]
    text = COUNT.sub(f'## Progress: {done+1}/{len(boxes)} concepts confirmed',text)
    text = STAMP.sub(f'*Last updated: {now()}*',text)
    with tempfile.NamedTemporaryFile(mode='w',dir=file.parent,encoding='utf-8',delete=False) as dst:
        dst.write(text)
        tmp = Path(dst.name)
    try:
        if file.read_text(encoding='utf-8') != raw:
            raise ValueError('Checklist changed. Reread before confirming.')
        tmp.chmod(file.stat().st_mode & 0o777)
        tmp.replace(file)
    finally:
        tmp.unlink(missing_ok=True)
    print(f'{done+1}/{len(boxes)} confirmed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    ops = parser.add_subparsers(dest='action',required=True)
    ls = ops.add_parser('find')
    ls.add_argument('topic',nargs='?',default='')
    ls.add_argument('--root',type=Path,default=Path.home()/'.claude'/'projects')
    ops.add_parser('create',help='Read JSON on stdin')
    for name in ('read','status','confirm'):
        op = ops.add_parser(name)
        op.add_argument('path',type=Path)
        if name == 'confirm':
            op.add_argument('number',type=int)
            op.add_argument('--covered',action='store_true')
            op.add_argument('--understood',action='store_true')
    a = parser.parse_args()
    if a.action == 'find':
        discover(a.root.expanduser(),a.topic)
    elif a.action == 'create':
        create(json.load(sys.stdin))
    elif a.action == 'read':
        file = a.path.expanduser()
        if file.suffix.lower()=='.md':
            print(file.read_text(encoding='utf-8'))
        elif file.suffix.lower()=='.jsonl':
            for role,text in turns(file):
                print(role+': '+text)
        else:
            raise ValueError('Use .md or .jsonl')
    elif a.action == 'status':
        update(a.path.expanduser(),None,False,False)
    else:
        update(a.path.expanduser(),a.number,a.covered,a.understood)


if __name__ == '__main__':
    try:
        main()
    except (OSError,ValueError,TypeError,KeyError) as exc:
        sys.exit(str(exc))
