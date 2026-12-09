"""Root adjudication; binds each reviewed proposal artifact to its digest."""
import hashlib,json
from pathlib import Path

OUT=Path(__file__).parent

def save(name, rejects, method):
    path=OUT/(name+'-proposals.json')
    raw=path.read_bytes(); payload=json.loads(raw.decode('utf8'))
    if 'patches' not in payload: payload['patches']=payload['proposals']
    ids={p['id'] for p in payload['patches']}
    assert set(rejects)<=ids, set(rejects)-ids
    report={'source':path.name,'source_sha256':hashlib.sha256(raw).hexdigest(),
        'reviewer':'root','method':method,
        'accepted_ids':[p['id'] for p in payload['patches'] if p['id'] not in rejects],
        'rejected':[{'id':i,'reason':reason} for i,reason in rejects.items()]}
    (OUT/(name+'-root-review.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

if __name__=='__main__':
    save('structural', {f'structural-{i:04d}':'Preserve repeated source-attested final-nun sheva in historical literature; source convention/intent uncertain, no silent editorial normalization.' for i in [692,*range(694,711)]},
         'Independent root review of all36 targets, supplied local contexts and source-disposition explanations.18 source-attested literary final-nun proposals withheld; unambiguous displaced/duplicate/orphan marks accepted.')
    rejects={f'variant-01611-{i:04d}':'Existing אַרְאֶה is correct hifil I shall SHOW you in both contexts; proposed qal would change meaning.' for i in [0,1]}
    rejects['variant-01413-0000']='Retain historical הֵנִיחַ in calmed/reassured his mind; valid distinct vocalization.'
    rejects['variant-01502-0000']='Retain historical והֵנִיחַ לשכב rather than standardize literary vowel variation.'
    save('extra-variants',rejects,
         'Independent grouped second review of every484 before/after/reason group covering710 proposals; first reviewer read every proposed occurrence context. Root additionally read complete candidate contexts for00904,01092,01093,01255,01260,01262,01413,01502,01611. Not a second individual reading of all710 contexts.')
    save('vav-restoration',{},'Independent root review of every proposed lexeme/form transformation and representative contexts. Three ambiguous groups were removed before freezing: צווארי, שכוונה, שליווהו. This is a narrowly scoped reversal of a reproduced preprocessing defect, not individual contextual review of every occurrence.')
    save('vav-context',{},'Independent root review of all13 occurrence contexts:12 my-neck possessives and1 plural-construct giraffe necks. All original letters retained.')
    save('vav-extra',{},'Independent root review of all21 occurrence contexts and all13 targets. Valid plural holam forms outside this proposal set retained by first reviewer after examining all75 candidates.')
    save('vav-additional',{},'Independent root lexical/morphological review of all132 target/reason groups covering370 proposals; first reviewer read all374 selected occurrence contexts. Root additionally read all6 grammatical-exception contexts. No second individual reading of all370 contexts is claimed.')
    save('missing-adjudicated',{},'Root reviewed all3 exact targets and contexts after independent reviewer verified the same names in the original pointed Hebrew source: Adhub fragments and Tarkhi. These resolve3 previously withheld tokens;19 remain withheld.')
