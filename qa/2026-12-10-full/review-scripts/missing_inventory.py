import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'packages/nakdimon-train/src'))
from nakdimon_train.data.annotations import MUTABLE_MARKS

OUT = Path(__file__).parent
WORD = re.compile(r'[\u05d0-\u05ea][\u05d0-\u05ea\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]*')
manifest = json.loads((ROOT/'hebrew_diacritized/qa/2026-12-09/quarantine.json').read_text(encoding='utf-8'))
documents = []
for item in manifest['files']:
    raw = (ROOT/'hebrew_diacritized'/item['destination']).read_bytes()
    text = raw.decode('utf-8')
    offset, lines = 0, []
    for no, line in enumerate(text.splitlines(keepends=True), 1):
        words = list(WORD.finditer(line))
        unmarked = [w for w in words if not any(c in MUTABLE_MARKS for c in w.group())]
        lines.append({'line':no,'offset':offset,'end':offset+len(line),
                      'characters':len(line),'hebrew_letters':sum('א'<=c<='ת' for c in line),
                      'words':len(words),'unmarked_words':len(unmarked),
                      'status':'missing_annotation' if unmarked else 'existing_annotation_or_nonhebrew',
                      'all_hebrew_unmarked':bool(words) and len(unmarked)==len(words),
                      'unmarked_token_spans':[[offset+w.start(),offset+w.end()] for w in unmarked]})
        offset += len(line)
    documents.append({'path':item['destination'], 'restore_path':item['source'],
                      'sha256':hashlib.sha256(raw).hexdigest(),'characters':len(text),
                      'hebrew_letters':sum(x['hebrew_letters'] for x in lines),
                      'words':sum(x['words'] for x in lines),'unmarked_words':sum(x['unmarked_words'] for x in lines),
                      'fully_unmarked_lines':sum(x['all_hebrew_unmarked'] for x in lines),'lines':lines})
report={'schema_version':1,'scope':'All four incomplete-niqqud quarantined stories',
        'offset_unit':'Unicode code points of raw UTF-8 decoded text, CRLF preserved',
        'documents':documents}
(OUT/'missing-inventory.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for i,d in enumerate(documents):
    print(i, d['path'], {k:v for k,v in d.items() if k not in {'path','restore_path','sha256','lines'}}, 'line_count',len(d['lines']))
if len(sys.argv)>1:
    d=documents[int(sys.argv[1])]
    text=(ROOT/'hebrew_diacritized'/d['path']).read_bytes().decode('utf-8')
    for l in d['lines']:
        print(f"LINE {l['line']} OFFSET {l['offset']} UNMARKED {l['unmarked_words']}/{l['words']}")
        print(text[l['offset']:l['end']])
