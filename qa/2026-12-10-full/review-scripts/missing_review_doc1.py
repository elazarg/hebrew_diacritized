"""Contextual review of all missing annotations in Lawrence; no corpus edits."""
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'packages/nakdimon-train/src'))
from nakdimon_train.data.annotations import fixed_text, render_annotations
sys.path.insert(0,str(Path(__file__).parent))
from missing_teacher import annotation_rows
OUT=Path(__file__).parent
d=json.loads((OUT/'missing-document-1.json').read_text(encoding='utf-8'))
source=(ROOT/'hebrew_diacritized'/d['path']).read_bytes().decode('utf-8')
source_url='https://shortstoryproject.com/he/סיפורים/לפוצץ-רכבת/'
specific={
683:('עָלִי','Ali is a person speaking, not leaves/poetic on.'),
937:('עָלַי','Take the risk upon myself: first-person preposition.'),
1272:('אַזְרַק','Return to Azraq: geographical name, not I will throw.'),
1312:('בְּתִקְוָוה','In the hope of participating: qamats, not holam; retain both vavs.'),
3322:('מִשְׁלַחְתֵּנוּ','Our expedition departed: noun expedition with first-person plural possessive, not spurious prefix segmentation.'),
4294:('אֵלַי','Before he reached me: to me, not gods.'),
4475:('וְעָלִי','And Ali said: personal name.'),
4677:('הַגַּלְעֵד','Large cairn on the southern ridge: memorial/stone pile, not Gilead region.'),
5433:('הַמְשֵׁךְ','Infinitive absolute before we shall continue, not the noun continuation.'),
6087:('בְּנוֹתְנִי','As I placed trust: first-person singular suffixed infinitive, not plural construct givers.'),
6099:('בְּאַנְשַׁי','Trust in my men: possessive my, not construct men of.'),
7029:('לְפָנַי','Train passes in front of me: first-person suffix, not before-of.'),
7113:('מֵעֲלֵה','Smaller than a fig leaf: from/than + construct leaf, not ascent noun.'),
7595:('לְפָנַי','Carriages crawl before me: first-person suffix.'),
7704:('אֵלַי','Soldiers paid no attention to me: first-person preposition.'),
7797:('עָלַי','Officers point at me: first-person preposition.'),
7893:('הַמֶּכָּאִי','Meccan clothing: adjective of Mecca. Public source supplies this marked form.'),
7903:('הָעָקָל','Braided Arab headband, aqal: public source points the loan noun with qamats.'),
7952:('וְהַבּוּרוּת','Their ignorance helped disguise the narrator: ignorance, not holes/pits; public source confirms shuruk.'),
8506:('מִיפְלֶח','Personal name Mifleh: public source explicitly supplies lamed segol.'),
8896:('עָלַי','They criticized me: first-person preposition.'),
8943:('עָלִי','Ali heard the noise: personal name.'),
9036:('עָלִי','Ali supported me: personal name.'),
9751:('עָלִי','Ali lay down: personal name.'),
9853:('עָלִי','Hazen, servant of Ali: personal name.'),
}
overrides=[]
for p in d['proposals']:
    if p['offset'] not in specific: continue
    after,reason=specific[p['offset']]
    after=render_annotations(p['before'],annotation_rows(after))
    overrides.append({'id':p['id'],'path':p['path'],'file_sha256':p['file_sha256'],'offset':p['offset'],'end':p['end'],
                      'before':p['before'],'teacher_after':p['after'],'after':after,'reason':reason})

uncertain=[]
for p in d['proposals']:
    if p['offset'] in {1329,6176,2064,4255,9870,9914,13399,17692,17695}:
        why={1329:'Source במעפל appears to transpose letters of במפעל. Public page has same typo; no mark-only repair can restore spelling.',
             6176:'Source בלתי נושא appears to transpose letters of נשוא. Do not manufacture gold with a different lexical reading.',
             2064:'Jebel/Jabal Druze place name split at unexpected apostrophe; regional pronunciation/mark placement needs adjudication.',
             4255:'Faisal name is misread as paytsel by teacher; exact old/full-spelling rendering needs adjudication.',
             9870:'Abaya cloak loan noun; teacher feminine adjective parse is suspect, but exact historical loanword vowel/dagesh convention needs adjudication.',
             9914:'Under my abaya cloak, not to-her-clouds or thickness; exact loanword vowels need adjudication.',
             13399:'Arabic personal name Tarkhi/Turki needs pronunciation confirmation.',
             17692:'Fragment of Arabic name Adhub, not preposition until; pronunciation needs confirmation.',
             17695:'Final fragment of Arabic name Adhub; existing source later points vav shuruk plus bet dagesh, requiring adjudication.'}[p['offset']]
        uncertain.append({'id':p['id'],'offset':p['offset'],'before':p['before'],'teacher_after':p['after'],'reason':why,'context':p['context']})
unresolved=[]
expected=[]
for p in d['unresolved']:
    if p['offset'] in {2067,3461}:
        expected.append({'id':p['id'],'offset':p['offset'],'before':p['before'],
                         'reason':'Final consonant or mater-plus-final fragment after apostrophe; vowel is on preceding letter, so fragment needs no marks.'})
    else:
        unresolved.append({**p,'reason':'Source orthography defect, likely intended gold-plated מוזהב; cannot repair by marks alone.' if p['offset']==7914 else 'Bani Sakhr tribal name: confirm Arabic loan-name pointing; teacher abstained.'})
report={'document_index':1,'path':d['path'],'file_sha256':d['sha256'],
        'reviewed_chunks_with_missing_text':[0,1,2,3,4,6,8],
        'review_scope':'Read all missing-text passages in chunks 0-4 and every isolated missing token/context in chunks 6/8. Existing annotated remainder retained; not certified by this review.',
        'coverage':d['coverage'],'teacher_proposals_reviewed':len(d['proposals']),
        'candidate_overrides':overrides,'additional_proposals':[],
        'reviewed_expected_unmarked':expected,'uncertain':uncertain,'unresolved':unresolved,
        'existing_annotation_findings':[{'word':'עֲלֵי הַקַּיִץ','suggestion':'עָלִי הֵקִיץ','reason':'Ali awoke from sleep; existing annotated paragraph misreads his name and the verb.'}],
        'sources':[source_url], 'corpus_edited':False,'independent_review_required':True}
(OUT/'missing-review-doc1.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'teacher_candidates_reviewed':len(d['proposals']),'overrides':len(overrides),'correctly_unmarked':len(expected),'uncertain':len(uncertain),'unresolved':len(unresolved)},indent=2))
