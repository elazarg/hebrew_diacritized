"""Compare cached historical-normalizer output with lossless teacher mark extraction."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'packages/nakdimon-train/src'))
sys.path.insert(0,str(Path(__file__).parent))
from nakdimon_train.data.conventions import normalize_marks
from nakdimon_train.data.annotations import render_annotations,fixed_text
from missing_teacher import WORD,annotation_rows
OUT=Path(__file__).parent
found=[]
for path in sorted(OUT.glob('missing-teacher-v2-*.json')):
    b=json.loads(path.read_text(encoding='utf-8'))
    if 'teacher_raw_response' not in b: continue
    pieces=[]
    for t in b['teacher_raw_response']:
        o=t.get('options',[])
        x=o[0] if o else t['word']
        if isinstance(x,list): x=x[0]
        pieces.append(x)
    extracted=normalize_marks(''.join(pieces))
    src=list(WORD.finditer(b['original_context']))
    raw=list(WORD.finditer(extracted))
    assert [fixed_text(x.group()) for x in src]==[fixed_text(x.group()) for x in raw]
    lookup={b['offset']+s.start():r.group() for s,r in zip(src,raw,strict=True)}
    for p in b['proposals']:
        new=render_annotations(p['before'],annotation_rows(lookup[p['offset']]))
        if p['after']!=new:
            found.append({**p,'old_normalized_after':p['after'],'raw_lossless_after':new,
                          'raw_response_artifact':path.name})
(OUT/'missing-normalizer-audit.json').write_text(json.dumps(found,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for p in found: print(p['id'],p['before'],p['old_normalized_after'],'=>',p['raw_lossless_after'])
print('Affected missing tokens:',len(found))
