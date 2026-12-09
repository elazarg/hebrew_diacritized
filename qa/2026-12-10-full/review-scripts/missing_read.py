import json
from pathlib import Path
import sys
base=Path(__file__).parent
doc=int(sys.argv[1])
indices=[int(v) for v in sys.argv[2:]]
for idx in indices:
    d=json.loads((base/f'missing-teacher-v2-{doc}-{idx:03}.json').read_text(encoding='utf-8'))
    print(f"DOCUMENT {doc} CHUNK {idx} OFFSET {d['offset']} END {d['end']}")
    text=d['original_context']
    for p in sorted(d['proposals'],key=lambda p:p['offset'],reverse=True):
        start=p['offset']-d['offset'];end=p['end']-d['offset']
        text=text[:start]+p['after']+text[end:]
    print(text)
    print('UNRESOLVED COUNT',len(d['unresolved']))
