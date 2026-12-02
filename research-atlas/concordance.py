"""Build a word-to-passage concordance without reproducing full editions."""
import base64
from collections import defaultdict
import gzip
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent.parent


def rows(path):
    with path.open() as stream:
        yield from (json.loads(line) for line in stream if line.strip())


def build():
    core = ROOT / 'kg/core'
    sources = {r['id'][6:]: r['url'] for r in rows(ROOT / 'data/catalog/documents.jsonl')
               if r['id'].startswith('utf8__')}
    terms = defaultdict(list)
    records = []
    annotations = {}
    for file in sorted(core.glob('*.jsonl')):
        book = file.stem.removesuffix('_units')
        if file.stem == book and (core / (book + '_units.jsonl')).exists():
            continue
        parents = {}
        if file.stem.endswith('_units'):
            parents = {r['id']: r.get('tamil_source') for r in rows(core / (book + '.jsonl'))}
        for r in rows(file):
            lines = r.get('tamil')
            if not lines or not isinstance(lines, list) or not all(isinstance(l,str) for l in lines):
                continue
            ident = r.get('id')
            if not ident and book in ('kural','naladiyar'):
                ident = f"{book}:{r['verse']}"
            if not ident:
                continue
            source = ((r.get('sources') or [{}])[0].get('file') or (r.get('tamil_source') if isinstance(r.get('tamil_source'),str) else None) or r.get('source')
                      or parents.get(r.get('record_id') or r.get('poem_id')) or '')
            if book in ('kural','naladiyar'):
                source = {'kural':'pmuni0001','naladiyar':'pmuni0016'}[book]
            if book == 'tiruvasagam':
                source = 'pmuni0003_01' if r['hymn'] <= 10 else 'pmuni0003_02'
            source = source.split(':')[0]
            if source in sources:
                annotations[source] = sources[source]
            else:
                source = ''
            index = len(records)
            records.append([ident,source])
            words = set(re.findall(r'[\u0B80-\u0BFF]+', unicodedata.normalize('NFC',' '.join(lines))))
            for word in sorted(words):
                terms[word].append(index)
    payload = json.dumps([records, terms, annotations],ensure_ascii=False,separators=(',',':')).encode()
    return len(records), base64.b64encode(gzip.compress(payload,mtime=0)).decode()
