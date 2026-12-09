"""Contextual review of all six Blockio story chunks; no corpus edits."""
import hashlib
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'packages/nakdimon-train/src'))
from nakdimon_train.data.annotations import fixed_text, render_annotations
sys.path.insert(0,str(Path(__file__).parent))
from missing_teacher import annotation_rows
OUT=Path(__file__).parent
d=json.loads((OUT/'missing-document-3.json').read_text(encoding='utf-8'))
source=(ROOT/'hebrew_diacritized'/d['path']).read_bytes().decode('utf-8')
source_url='https://shortstoryproject.com/stories/interruption-of-service/'
source_original='https://shortstoryproject.com/other_lang/interrupcion-del-servicio/'
corrections=[]
names={'אלדה':'אֶלְדָה','מאלדה':'מֵאֶלְדָה','לאלדה':'לְאֶלְדָה','ואלדה':'וְאֶלְדָה','רומינה':'רוֹמִינָה'}
specific={
1735:('וְהַסְּפָרוֹת','Numbers on the address note have faded; digits/sefarot, not literature/sifrut.'),
2118:('שִׁילַּמְתְּ','Son addresses his mother: second-person feminine past, not masculine.'),
2231:('שָׁכַחְתְּ','Son addresses his mother: second-person feminine past, not masculine.'),
2303:('שֶׁאָמַרְתְּ','Something you said to her: son addresses mother, feminine past.'),
4064:('דּוּדֵי','Water tanks on the roofs: construct plural of tank, not my uncle.'),
7496:('שָׁם','Answer to where the bathroom is: there, not name.'),
9103:('אֵלַי','Invite you to my place: to me, not gods/construct divine.'),
}
for p in d['proposals']:
    if p['before'] in names:
        after=names[p['before']]
        reason='Personal names Elda and Romina confirmed by original/English story; no possessive he mappiq, preserve all original full-spelling letters.'
    elif p['offset'] in specific:
        after,reason=specific[p['offset']]
    else:
        continue
    after=render_annotations(p['before'],annotation_rows(after))
    corrections.append({'id':p['id'],'path':p['path'],'file_sha256':p['file_sha256'],
                        'offset':p['offset'],'end':p['end'],'before':p['before'],
                        'teacher_after':p['after'],'after':after,'reason':reason,
                        'source_url':source_url if p['before'] in names else None})

additions=[]
for p in d['unresolved']:
    if p['before']=='יק':
        continue
    after,reason={
        9152:('לְ','Interrupted preposition to/for before ellipsis: retain the source letter and add sheva.'),
        11009:('שֶׁ','Interrupted relative complementizer before ellipsis: shin dot and segol.'),
        11421:('אֵםוּבֵן','Concatenated metadata hashtag mother-and-son; add marks without introducing spaces.'),
    }[p['offset']]
    additions.append({**p,'after':render_annotations(p['before'],annotation_rows(after)),
                      'reason':reason,'status':'reviewed_proposal_pending_independent_review'})

# Mixed annotation in a concatenated metadata hashtag: existing shin dots stay.
before='רגשׁותאשׁם'
offset=source.index(before)
after=render_annotations(before,annotation_rows('רִגְשׁוֹתאָשָׁם'))
additions.append({'id':'missing-3-mixed-metadata','path':d['path'],'file_sha256':d['sha256'],
                  'offset':offset,'end':offset+len(before),'before':before,'after':after,
                  'reason':'Complete missing vowels in guilt-feelings metadata hashtag; retain original shin dots and concatenated spelling.',
                  'status':'reviewed_proposal_pending_independent_review'})
assert all(fixed_text(p['before'])==fixed_text(p['after']) for p in corrections+additions)
uncertain=[]
for p in d['proposals']:
    if 'גווארני' in p['before']:
        uncertain.append({'id':p['id'],'before':p['before'],'teacher_after':p['after'],
                          'reason':'Guarani language name confirmed in original, but exact full-spelling placement across doubled vav deserves independent review.'})
report={'document_index':3,'path':d['path'],'file_sha256':d['sha256'],
        'reviewed_chunks':[0,1,2,3,4,5], 'reviewed_lines':[1,len(d['coverage'])],
        'review_scope':'Read every rendered sentence including existing annotated tail and metadata. Teacher candidates reviewed contextually; retain all candidates except listed overrides and flagged ambiguity.',
        'corpus_edited':False,'teacher_proposals_reviewed':len(d['proposals']),
        'candidate_overrides':corrections,'additional_proposals':additions,
        'reviewed_expected_unmarked':[{'id':'missing-3-3-8220','offset':8220,'before':'יק',
                                      'reason':'Suffix fragment after apostrophe in קטנצ\'יק: yod is mater for hiriq on preceding tsadi; final qof needs no mark. Both letters correctly unmarked.'}],
        'uncertain':uncertain,
        'existing_annotation_findings':[{'word':'שֶׁרְבָבָה','suggestion':'שִׁרְבְּבָה','reason':'She pursed her lips: piel past; pre-existing annotated tail was not overwritten by missing-only teacher workflow.'},
                                         {'word':'הֲלָכָה','suggestion':'הָלְכָה','reason':'The atmosphere became darker: past feminine go, not halakha noun; pre-existing tail left intact.'}],
        'sources':[source_url,source_original],
        'independent_review_required':True}
(OUT/'missing-review-doc3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'teacher_candidates_reviewed':len(d['proposals']),'overrides':len(corrections),'additions':len(additions),'correctly_unmarked':1,'uncertain':len(uncertain)},indent=2))
