"""Review Konwicki missing-text passages; immutable corpus is not edited."""
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'packages/nakdimon-train/src'))
from nakdimon_train.data.annotations import fixed_text, render_annotations
sys.path.insert(0,str(Path(__file__).parent))
from missing_teacher import annotation_rows
OUT=Path(__file__).parent
d=json.loads((OUT/'missing-document-2.json').read_text(encoding='utf-8'))
specific={
104:('לִדְרָקוֹן','Dragon is the soldier nickname; prefix before the noun-initial sheva takes hiriq.'),
325:('לַצּוֹם','Compensation for the days-long fast: noun fast, not infinitive to fast.'),
1360:('בְּשׁוּרָה','Military drill command to form a row: row, not news/gospel.'),
5908:('יָפָה','Beautiful vehicle: feminine adjective agreeing with machine.'),
7561:('הַחַוָּוה','The farm: normalization incorrectly changed qamats before doubled vav into holam.'),
7719:('הַחַוָּוה','The farm: retain consonantal doubled-vav spelling with qamats.'),
12295:('שְׁלֵוָוה','The surroundings were peaceful, feminine adjective: normalization introduced erroneous holam.'),
13709:('בָּרוֹבֶה','Remembered the rifle; not in-most-of-her. Following sentence explicitly discusses its stock.'),
14643:('מַאוּזֶר','Mauser pistol brand/model, not adjective girded.'),
15026:('הַמַּאוּזֶר','The Mauser pistol: model name, not adjective girded.'),
15838:('כַּוָּונָה','With the intention of helping: normalization introduced erroneous holam on doubled vav.'),
16950:('מוּכָנוּתָם','Their willingness/readiness to give everything: abstract noun with suffix.'),
18301:('בְּשַׁלְוָוה','Calmly: doubled-vav noun has qamats, not normalized holam.'),
18842:('נִיעוֹרוּ','Prisoners came alive/awoke: plural finite verb, not a possessive noun; holam then final shuruk.'),
}
overrides=[]
for p in d['proposals']:
    if p['offset'] not in specific: continue
    after,reason=specific[p['offset']]
    after=render_annotations(p['before'],annotation_rows(after))
    overrides.append({'id':p['id'],'path':p['path'],'file_sha256':p['file_sha256'],'offset':p['offset'],'end':p['end'],
                      'before':p['before'],'teacher_after':p['after'],'after':after,'reason':reason})
expected=[]; additions=[]; uncertain=[]
for p in d['unresolved']:
    if p['offset']==8178:
        additions.append({**p,'after':render_annotations(p['before'],annotation_rows('מֵהַפפ')),
                          'reason':'Add missing marks to from-the prefix before the PPD firearm acronym; retain acronym letter names unexpanded.',
                          'status':'reviewed_proposal_pending_independent_review'})
    elif p['offset'] in {24074,24078,24082,30868}:
        uncertain.append({**p,'reason':'Expressive nonlexical animal-call/shout; vowel length/phonetic rendition not established by orthography. Requires explicit annotation convention rather than a guessed lexical parse.'})
    else:
        expected.append({'id':p['id'],'offset':p['offset'],'before':p['before'],
                         'reason':'Final he/samekh apostrophe fragment or acronym fragment; no independently pronounced vowel to add. Metadata WWII abbreviation retained unexpanded.'})
report={'document_index':2,'path':d['path'],'file_sha256':d['sha256'],
        'reviewed_chunks_with_missing_text':list(range(12))+[14,15],
        'review_scope':'Read every missing-text paragraph in chunks0-9 and every isolated candidate/unresolved context in later annotated passages. Existing annotated tail not certified.',
        'coverage':d['coverage'],'teacher_proposals_reviewed':len(d['proposals']),
        'candidate_overrides':overrides,'additional_proposals':additions,
        'reviewed_expected_unmarked':expected,'uncertain':uncertain,
        'existing_annotation_findings':[{'word':"קוֹזַ'יְולֹק",'suggestion':"קוֹזְ'יוֹלֶק",'reason':'Existing annotated tail repeatedly misplaces vowels of same Polish name correctly rendered throughout missing-text passages.'}],
        'corpus_edited':False,'independent_review_required':True}
(OUT/'missing-review-doc2.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'teacher_candidates_reviewed':len(d['proposals']),'overrides':len(overrides),'additions':len(additions),'correctly_unmarked':len(expected),'uncertain':len(uncertain)},indent=2))
