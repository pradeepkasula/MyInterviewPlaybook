"""Question index and duplicate check for the playbook.

Usage (from the repo root):
  python -I _tools/qindex.py check            # new questions vs everything else; exit 1 on a near-duplicate
  python -I _tools/qindex.py check --closest  # also print the two closest existing questions for each new one
  python -I _tools/qindex.py log 2 2026-12-28 # append the new questions to _tools/daily-log.json (run before build)
  python -I _tools/qindex.py build            # rewrite _tools/question-index.json from the sources
  python -I _tools/qindex.py stats            # question counts per track and topic

Sources scanned
  _src/<track>/<topic>.md     lines that start with "### Q:"
  systemdesign/index.html     <p class="q"> questions (hand-written guide)
  coupang/index.html          sentences that end with "?" (prep catalog)

A question is "new" when its normalized text is not in _tools/question-index.json.
Daily runs: see _tools/DAILY.md.
"""
import difflib
import glob
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
INDEX = os.path.join(ROOT, '_tools', 'question-index.json')
STOP = set('''a an the and or of to in on for with without is are be do does how what why when which who
you your it its this that these those can should would will vs versus between from by as at into
there their explain describe difference differences use using used way ways best one two'''.split())
JACCARD_LIMIT = 0.6   # share of content words in common
RATIO_LIMIT = 0.8     # character similarity of the content words, counted only with some word overlap


def norm(text):
    text = html.unescape(re.sub(r'<[^>]+>', ' ', text))
    text = re.sub(r'\{\w+\}\s*$', '', text)
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9@#+.]+', ' ', text.lower())).strip()


def tokens(text):
    return {w.strip('.') for w in norm(text).split() if w.strip('.') and w.strip('.') not in STOP}


def collect():
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, '_src', '*', '*.md'))):
        track = os.path.basename(os.path.dirname(path))
        topic = os.path.splitext(os.path.basename(path))[0]
        section = ''
        for ln in open(path, encoding='utf-8'):
            if ln.startswith('## '):
                section = ln[3:].strip()
            m = re.match(r'### Q:\s*(.*?)\s*\{(\w+)\}\s*$', ln)
            if m:
                out.append(dict(track=track, topic=topic, section=section, type=m.group(2), text=m.group(1)))
    sd = os.path.join(ROOT, 'systemdesign', 'index.html')
    if os.path.exists(sd):
        raw = open(sd, encoding='utf-8').read()
        for m in re.finditer(r'<p class="q[^"]*"><strong><span class="qid">([^<]+)</span>(.*?)</strong></p>', raw, flags=re.S):
            out.append(dict(track='systemdesign', topic='guide', section=m.group(1).strip(), type='',
                            text=re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))).strip()))
    co = os.path.join(ROOT, 'coupang', 'index.html')
    if os.path.exists(co):
        raw = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', open(co, encoding='utf-8').read(), flags=re.S)
        text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', raw)))
        for s in re.findall(r'[A-Z][^.?!]{15,200}\?', text):
            out.append(dict(track='coupang', topic='catalog', section='', type='', text=s.strip()))
    return out


def similar(a, b):
    ta, tb = tokens(a), tokens(b)
    jac = len(ta & tb) / len(ta | tb) if ta and tb else 0.0
    ka = ' '.join(w for w in norm(a).split() if w.strip('.') not in STOP)
    kb = ' '.join(w for w in norm(b).split() if w.strip('.') not in STOP)
    ratio = difflib.SequenceMatcher(None, ka, kb).ratio()
    return jac, ratio


def load_index():
    if not os.path.exists(INDEX):
        return set()
    return {norm(q['text']) for q in json.load(open(INDEX, encoding='utf-8'))['questions']}


def check():
    qs = collect()
    known = load_index()
    new = [q for q in qs if norm(q['text']) not in known]
    bad = 0
    for q in new:
        for other in qs:
            if other is q:
                continue
            jac, ratio = similar(q['text'], other['text'])
            if jac >= JACCARD_LIMIT or (ratio >= RATIO_LIMIT and jac >= 0.3):
                bad += 1
                print('NEAR-DUPLICATE (jaccard %.2f, ratio %.2f)\n  new:      [%s/%s] %s\n  existing: [%s/%s] %s' % (
                    jac, ratio, q['track'], q['topic'], q['text'], other['track'], other['topic'], other['text']))
    if '--closest' in sys.argv:
        for q in new:
            best = sorted(((max(similar(q['text'], o['text'])), o) for o in qs if o is not q), key=lambda x: -x[0])[:2]
            print('[%s/%s] %s\n    ' % (q['track'], q['topic'], q['text']) + '\n    '.join('%.2f [%s/%s] %s' % (sc, o['track'], o['topic'], o['text']) for sc, o in best))
    print('%d questions in sources, %d new since the index, %d near-duplicate pairs' % (len(qs), len(new), bad))
    return 1 if bad else 0


def build():
    qs = collect()
    for q in qs:
        q['key'] = norm(q['text'])
    json.dump(dict(note='Generated by _tools/qindex.py build. Every question in the playbook, for duplicate checks.',
                   count=len(qs), questions=qs), open(INDEX, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('wrote %s (%d questions)' % (os.path.relpath(INDEX, ROOT), len(qs)))
    return 0


def log_day():
    args = [a for a in sys.argv[2:] if not a.startswith('--')]
    if len(args) != 2:
        print('usage: qindex.py log <day> <YYYY-MM-DD>')
        return 2
    day, date = int(args[0]), args[1]
    known = load_index()
    new = [dict(track=q['track'], topic=q['topic'], section=q['section'], type=q['type'], text=q['text'])
           for q in collect() if norm(q['text']) not in known]
    path = os.path.join(ROOT, '_tools', 'daily-log.json')
    log = json.load(open(path, encoding='utf-8'))
    tracks_before = {q['track'] for q in json.load(open(INDEX, encoding='utf-8'))['questions']}
    log['days'].append(dict(day=day, date=date, count=len(new),
                            new_tracks=sorted({q['track'] for q in new} - tracks_before), added=new))
    json.dump(log, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('logged day %d (%s): %d questions' % (day, date, len(new)))
    return 0


def stats():
    counts = {}
    for q in collect():
        counts.setdefault(q['track'], {}).setdefault(q['topic'], 0)
        counts[q['track']][q['topic']] += 1
    for t in sorted(counts):
        print('%-14s %4d  %s' % (t, sum(counts[t].values()), ', '.join('%s %d' % kv for kv in sorted(counts[t].items()))))
    return 0


if __name__ == '__main__':
    cmd = next((a for a in sys.argv[1:] if not a.startswith('--')), 'check')
    sys.exit({'check': check, 'build': build, 'stats': stats, 'log': log_day}[cmd]())
