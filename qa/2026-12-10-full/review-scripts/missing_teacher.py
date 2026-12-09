"""Create missing-only candidate annotations; does not edit corpus text."""
import hashlib
import json
from pathlib import Path
import re
import sys
import time
import requests

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'packages/nakdimon-train/src'))
from nakdimon_train.data.annotations import MARK_CODES, MUTABLE_MARKS, fixed_text, letter_anchors, render_annotations
from nakdimon_train.data.silver import DICTA_URL
from nakdimon_train.data.conventions import normalize_marks

OUT = Path(__file__).parent
WORD = re.compile(r'[\u05d0-\u05ea][\u05d0-\u05ea\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]*')
NAMES = {v:k for k,v in MARK_CODES.items()}
inventory = json.loads((OUT/'missing-inventory.json').read_text(encoding='utf-8'))
def teacher(text):
    payload={'task':'nakdan','genre':'modern','data':text,'addmorph':False,
             'keepqq':False,'nodageshdefmem':False,'patachma':False,'keepmetagim':True}
    response=requests.post(DICTA_URL,json=payload,headers={'content-type':'text/plain;charset=UTF-8'},timeout=45)
    response.raise_for_status()
    raw=response.json()
    if not isinstance(raw,list):
        raise ValueError('Unexpected API response, expected token list')
    words=[]
    for token in raw:
        options=token.get('options',[])
        selected=options[0] if options else token['word']
        if isinstance(selected,list) and selected and isinstance(selected[0],str):
            selected=selected[0]
        if not isinstance(selected,str):
            raise ValueError('Unexpected teacher option schema')
        words.append(selected)
    return normalize_marks(''.join(words)),raw

def chunks(text, maximum=2200):
    start = 0
    while start < len(text):
        end = min(start+maximum, len(text))
        if end < len(text):
            # Prefer sentence/paragraph context boundaries; never split a word.
            possible = [m.end() for m in re.finditer(r'[.!?…]\s+|\r?\n', text[start:end]) if m.end()>maximum//2]
            end = start + possible[-1] if possible else text.rfind(' ', start, end)+1
            if end <= start:
                end = min(start+maximum, len(text))
        yield start, end, text[start:end]
        start = end

def annotation_rows(dotted):
    rows=[]
    for a in letter_anchors(dotted):
        pos=a['offset']+1
        marks=[]
        while pos<len(dotted) and dotted[pos] in MUTABLE_MARKS:
            marks.append(NAMES[dotted[pos]])
            pos+=1
        rows.append({'index':a['index'],'letter':a['letter'],'marks':marks})
    return rows

def main():
    selected = [int(v) for v in sys.argv[1:]] if len(sys.argv)>1 else [3,1,2,0]
    for docidx in selected:
        doc=inventory['documents'][docidx]
        source=(ROOT/'hebrew_diacritized'/doc['path']).read_bytes().decode('utf-8')
        rawhash=hashlib.sha256(source.encode('utf-8')).hexdigest()
        assert rawhash==doc['sha256']
        blocks=[]
        for idx,(start,end,context) in enumerate(chunks(source)):
            path=OUT/f'missing-teacher-v2-{docidx}-{idx:03}.json'
            if path.exists():
                block=json.loads(path.read_text(encoding='utf-8'))
                assert block['file_sha256']==rawhash and block['offset']==start and block['end']==end
                blocks.append(block)
                continue
            missing=[m for m in WORD.finditer(context) if not any(c in MUTABLE_MARKS for c in m.group())]
            block={'document_index':docidx,'chunk':idx,'path':doc['path'],'file_sha256':rawhash,
                   'offset':start,'end':end,'original_context':context,'teacher_url':DICTA_URL,
                   'teacher_settings':{'genre':'modern','keepqq':False,'normalizer':'nakdimon_train.data.conventions.normalize_marks'},
                   'proposals':[],'unresolved':[]}
            if not missing:
                block['status']='already_annotated_no_teacher_call'
            else:
                prompt=fixed_text(context)
                block['teacher_input']=prompt
                try:
                    output,rawresponse=teacher(prompt)
                    block['teacher_raw_response']=rawresponse
                    block['teacher_output']=output
                    srcwords=list(WORD.finditer(context))
                    teachwords=list(WORD.finditer(output))
                    source_bases=[fixed_text(w.group()) for w in srcwords]
                    teacher_bases=[fixed_text(w.group()) for w in teachwords]
                    if source_bases!=teacher_bases:
                        block.update(status='rejected_word_alignment', source_bases=source_bases, teacher_bases=teacher_bases)
                        block['unresolved']=[{'offset':start+w.start(),'end':start+w.end(),'before':w.group(),'reason':'Teacher word sequence failed exact alignment'} for w in missing]
                    else:
                        block['status']='teacher_candidates_need_context_review'
                        for s,t in zip(srcwords,teachwords,strict=True):
                            if any(c in MUTABLE_MARKS for c in s.group()):
                                continue
                            record={'id':f'missing-{docidx}-{idx}-{start+s.start()}', 'path':doc['path'],
                                    'file_sha256':rawhash,'offset':start+s.start(),'end':start+s.end(),
                                    'before':s.group(),'teacher_token':t.group(),
                                    'line':source.count('\n',0,start+s.start())+1,
                                    'context':source[max(0,start+s.start()-130):min(len(source),start+s.end()+130)]}
                            try:
                                rows=annotation_rows(t.group())
                                after=render_annotations(s.group(),rows)
                                if not any(c in MUTABLE_MARKS for c in after):
                                    raise ValueError('Teacher supplied no marks; acronym/proper name requires review')
                                record.update(after=after,annotations=rows,
                                              reason='Missing token annotation; documented Dicta teacher proposal, immutable-letter renderer validated; contextual review pending.',
                                              status='teacher_proposal_requires_review')
                                block['proposals'].append(record)
                            except ValueError as exc:
                                record.update(reason=str(exc))
                                block['unresolved'].append(record)
                except Exception as exc:
                    block.update(status='teacher_error',error=f'{type(exc).__name__}: {exc}')
                    block['unresolved']=[{'offset':start+w.start(),'end':start+w.end(),'before':w.group(),'reason':'Teacher error'} for w in missing]
                time.sleep(1)
            path.write_text(json.dumps(block,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            blocks.append(block)
            print(json.dumps({'doc':docidx,'chunk':idx,'status':block['status'],'proposals':len(block['proposals']),'unresolved':len(block['unresolved'])}),flush=True)
        proposals=[p for b in blocks for p in b['proposals']]
        unresolved=[p for b in blocks for p in b['unresolved']]
        coverage=[]
        for line in doc['lines']:
            ps=[p for p in proposals if line['offset']<=p['offset']<line['end']]
            us=[p for p in unresolved if line['offset']<=p['offset']<line['end']]
            coverage.append({**line,'teacher_proposed_tokens':len(ps),'unresolved_tokens':len(us),
                             'review_status':'pending' if line['unmarked_words'] else 'existing_annotations_retained'})
        report={**doc,'chunks':len(blocks),'proposals':proposals,'unresolved':unresolved,'coverage':coverage,'corpus_edited':False}
        report.pop('lines',None)
        (OUT/f'missing-document-{docidx}.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'doc':docidx,'finished':True,'proposals':len(proposals),'unresolved':len(unresolved)}),flush=True)
    reports=[json.loads(p.read_text(encoding='utf-8')) for p in sorted(OUT.glob('missing-document-*.json'))]
    final={'schema_version':1,'status':'teacher_candidates_pending_independent_context_review',
           'scope':'Missing annotations in four quarantined stories; existing marked tokens retained',
           'offset_unit':'Unicode code points of raw UTF-8 decoded text, CRLF preserved','corpus_edited':False,
           'teacher_url':DICTA_URL,'proposals':[p for d in reports for p in d['proposals']],
           'unresolved':[dict(p,path=d['path'],file_sha256=d['sha256']) for d in reports for p in d['unresolved']],
           'coverage':[{'path':d['path'],'file_sha256':d['sha256'],'lines':d['coverage']} for d in reports]}
    (OUT/'missing-proposals.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':
    main()
