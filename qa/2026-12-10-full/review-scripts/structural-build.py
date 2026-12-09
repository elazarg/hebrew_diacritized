"""Reproducible read-only disposition of every structural flag in the full pass."""
import collections
import hashlib
import json
from pathlib import Path
import re

from nakdimon_train.data.annotations import fixed_text, validate_marks

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'hebrew_diacritized'
OUT = Path(__file__).parent
SOURCE = ROOT / 'models/corpus-audit/post/issues.json'
issues = json.loads(SOURCE.read_bytes().decode('utf8'))
assert len(issues) == 881
cache = {}
def read(path):
    if path not in cache:
        raw = (DATA/path).read_bytes()
        cache[path] = raw.decode('utf8'), hashlib.sha256(raw).hexdigest()
    return cache[path]

decisions = {}
patches = []
def propose(index, before, after, reason):
    x = issues[index]
    text, digest = read(x['path'])
    lo, hi = max(0,x['offset']-100), min(len(text),x['end']+100)
    starts = [m.start()+lo for m in re.finditer(re.escape(before), text[lo:hi])]
    starts = [p for p in starts if p <= x['offset'] and p+len(before) >= x['end']]
    assert len(starts)==1, (index, before, starts)
    start=starts[0]; end=start+len(before)
    assert fixed_text(before)==fixed_text(after) and before!=after
    validate_marks(after)
    p=dict(id=f'structural-{index:04d}',path=x['path'],sha256=digest,source_sha256=digest,
           offset=start,end=end,before=before,after=after,reason=reason,
           line=text[:start].count('\n')+1,role=x['role'],issue_index=index,
           context=text[max(0,start-100):end+100],status='proposed_for_independent_review')
    patches.append(p)
    decisions[index]=dict(disposition='proposed_mark_only_repair',proposal_id=p['id'],reason=reason,
                          review_method='Individual supplied context read and original raw span verified.')

# Each index below was read in its own source context. No wildcard propagation.
propose(675,'לאָסָוןֹ','לָאָסוֹן','In the lament alas the disaster, the word ason has displaced vowels: put holam on its vav and restore the aleph vowel; all letters stay fixed.')
propose(677,'וזְקָןֵ','וְזָקֵן','The old man contradicts the young man: restore conjunction plus zaken; the tsere belongs on qof, not the final nun.')
propose(679,'אדָוןֹ','אָדוֹן','Vocative sir/adon: restore aleph qamats and holam on vav rather than final nun; retain full spelling.')
for i in [676,681,682,692,693,*range(694,711),711,712]:
    x=issues[i]
    reasons={
        676:'Extraneous final-nun sheva on independent ken; its tsere is already on kaf.',
        681:'Duplicate stray holam on final nun of mamon; the vowel is already correctly on vav.',
        682:'Duplicate stray segol on final nun of ben; the vowel is already correctly on bet.',
        692:'The literary feminine-plural object suffix -en in she met them is complete on shin; final nun has a stray sheva. Preserve the literary suffix and all earlier marks.',
        693:'Past narrative vayiven already has its segol on bet; the second segol on final nun is extraneous.',
        711:'Conjunction yaan already has its two patah vowels; the additional patah on final nun is extraneous.',
        712:'Adjective last/aharon already has holam on vav; the holam on final nun is an extra mark.',
    }
    reason=reasons.get(i,'The serpent/peten has both segol vowels on pe and tav; the final-nun sheva is extraneous. Preserve the historical wording and all other marks. This source-level repeated typo also appears in the online transcription, so this is an editorial proposal, not a claim of local-only corruption.')
    propose(i,x['text'],x['text'][0],reason)
propose(680,'ו ּ','וּ ','The shuruq of yippareu has drifted across the following space; attach it to the existing final vav and retain that word separator.')
propose(683,'ו ּ','וּ ','The shuruq of mahu has drifted across the following space; attach it to the existing vav and preserve the separator.')
propose(687,'שׁאֶמָרְוּ ּ','שֶׁאָמְרוּ ','As some of them said: the given letters unambiguously spell sheamru. Restore their misplaced vowels and remove the unattached duplicate dagesh; preserve following whitespace.')
propose(688,' ׁ',' ','The word taanu is complete and the following parenthesis starts a gloss; this unattached shin dot has no shin to qualify.')
propose(689,' ָּפִ',' פָּ','In the Aramaic quotation one branches to the lung, the detached dagesh/qamats belong on the pe of parish. The adjacent parallel parish to the liver confirms the reading; replace its misplaced hiriq without changing letters.')
propose(690,' ּ',' ','An unattached dagesh lies between complete etsem and vekhol; it cannot qualify the final mem or the already-pointed conjunction.')
propose(860,' ׁ',' ','An unattached shin dot separates the complete adjective hahavivim and a parenthesized aside; no adjacent shin can carry it.')
propose(876,'מִרֵּ','מֵרֵ','Except for Ryle: remove the non-Biblical resh dagesh and use the min-prefix vowel before resh. Preserve the name transcription itself.')
propose(877,'אַּ','אַ','An aleph dagesh in the modern food-name transcription tsadziki is spurious. Remove only that dagesh; do not respell the name or standardize its remaining vowels.')

source_defects={
    673:'The word kmo is split internally by a space (כ ְּמוֹ). A full repair requires removing that non-mark separator; leave intact rather than conceal it by merely moving marks.',
    674:'The sentence requires veyadati but has initial final-nun in place of vav (ןְיָדַעְתִּי). This is a base-letter OCR defect; no mark-only fix.',
    678:'The orphan hiriq precedes כְנַס where the sentence requires nikhnas. The base nun is missing; deleting the orphan would conceal a source defect.',
    684:'Gvirti is split by a space after its gimel. The intended word needs separator repair, outside marks-only authorization.',
    685:'The orphan hiriq before הְיוֹת signals a missing lamed in lihyot. A full correction needs a base letter.',
    686:'A dagesh precedes parsa on its own after newline. It might be a displaced pe dagesh or remnant of missing shuruq-vav; preserve pending original-source verification.',
    691:'Crichton and the following review heading are concatenated. Removing final-nun sheva alone would hide a missing word boundary.',
    861:'The orphan sheva before ahar likely belongs to a lost conjunction vav. The complete sentence needs a base-letter source repair.',
    862:'Concatenated glossary entries: wagoner/flat-nosed are joined. Mark removal alone cannot recover entry boundaries.',
    863:'Concatenated glossary entries: lashon/bemashmaut are joined. Preserve until source boundaries are repaired.',
    864:'The glossary has ארןך, evidently damaged base letters in arukh. No mark-only repair can restore the word.',
    867:'The prose contains merged שבהםהתבקש and a mispointed בהם. Its missing boundary must be repaired from source first.',
    869:'The proper name has doubled final nun in טרפיןן. Removing sheva cannot repair the damaged name spelling.',
}
metadata_indices={865,866,870,871,872,873,874,875,878,879,880}
for i,x in enumerate(issues):
    text,digest=read(x['path'])
    assert text[x['offset']:x['end']]==x['text'], i
    if i in decisions:
        continue
    if x['category']=='conflicting_vowels':
        # All 632 instances, not a sample: validate every flagged cluster against
        # the same named Biblical orthography, including four directional forms.
        lo=x['offset'];hi=x['end']
        while lo and not text[lo-1].isspace():lo-=1
        while hi<len(text) and not text[hi].isspace():hi+=1
        word=text[lo:hi]
        assert 'רוּשָׁל' in word and 'ירושל' in fixed_text(word) and x['text'] in {'לִַ','לִָ','לְַ','לְָ'}, (i,word)
        decisions[i]=dict(disposition='retain_valid_biblical_orthography',group='jerusalem_unwritten_yod',
            reason='The written Jerusalem form omits yod; its vowel or sheva is retained beside the lamed vowel. Both ordinary and directional/pausal forms are valid Masoretic source notation.',
            review_method='Exhaustive token/convention grouping: every instance matched the named Jerusalem orthography; no arbitrary example cap.',word=word)
    elif x['path']=='biblical/bible.txt' or x['path']=='rabanit/rambam_mamre.txt':
        assert x['category']=='vowel_on_final_letter_review_only' and x['text']=='ןָ'
        decisions[i]=dict(disposition='retain_valid_biblical_orthography',group='feminine_plural_final_nun_qamats',
            reason='Authentic Biblical feminine-plural ending written final nun plus qamats without final he. Rambam explicitly quotes the Torah incipit; preserve it.',
            review_method='Every one of the 41 Biblical contexts and the Rambam quotation read; grouped by the same documented suffix convention.')
    elif x['category']=='unmarked_long_line_review_only':
        if x['path'].startswith('quarantine/'):
            decisions[i]=dict(disposition='delegated_missing_annotation',group=x['path'],
                reason='Completely unpointed prose line in one of the four known incomplete source documents. Requires complete contextual annotation, owned by root missing-passage workflow.',
                review_method='Exhaustive line-level classification and source/hash checks, grouped by known incomplete document; no claim of linguistic annotation review.')
        else:
            assert x['text'].startswith('#')
            decisions[i]=dict(disposition='retain_metadata_source',group='hashtag_metadata',reason='This undotted line consists of website hashtag metadata, not an omitted story paragraph.',review_method='Entire flagged metadata line read.')
    elif i in metadata_indices:
        decisions[i]=dict(disposition='source_defect_no_mark_only_repair',group='concatenated_hashtag_metadata',reason='Machine-pointed hashtag concatenates words (e.g. magical realism/animals/double lives) without required separators. Preserve source metadata verbatim; isolated mark removal would conceal invalid word boundaries.',review_method='Every supplied flagged hashtag context read individually.')
    else:
        assert i in source_defects, (i,x)
        decisions[i]=dict(disposition='source_defect_no_mark_only_repair',reason=source_defects[i],review_method='Individual supplied context read and exact source span verified.')

assert len(decisions)==len(issues)
grouped=collections.defaultdict(list)
for p in patches:grouped[p['path']].append(p)
for path, pp in grouped.items():
    text,_=read(path); edited=text;last=len(text)
    for p in sorted(pp,key=lambda p:p['offset'],reverse=True):
        assert p['end']<=last
        edited=edited[:p['offset']]+p['after']+edited[p['end']:];last=p['offset']
    assert fixed_text(text)==fixed_text(edited)
counts=collections.Counter(v['disposition'] for v in decisions.values())
report=dict(schema_version=1,scope='All 881 structural flags in post/issues.json, including historical/Biblical, unused, training, and quarantine sources.',
            source_manifest_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            original_corpus_revision='28b8d99',offset_unit='Unicode codepoints in original UTF-8 decoded raw bytes, CRLF retained; end exclusive.',
            counts=dict(counts),patch_count=len(patches),patches=patches,
            coverage=[dict(issue_index=i,category=x['category'],path=x['path'],role=x['role'],offset=x['offset'],end=x['end'],line=x['line'],before=x['text'],sha256=read(x['path'])[1],**decisions[i]) for i,x in enumerate(issues)],
            sources=[
                {'url':'https://www.mechon-mamre.org/i/t/t0119.htm','supports':'Attested final-nun qamats forms in Genesis 19.'},
                {'url':'https://he.wikisource.org/wiki/ויקיטקסט:מבוא_למקרא_על_פי_המסורה/פרק_ב','supports':'Jerusalem directional spelling with adjacent lamed patah/sheva (Isaiah 36:2).'},
                {'url':'https://benyehuda.org/read/30691','supports':'Source attests the same isolated final-nun sheva in Regelson; proposed editorial mark repair, not source transcription claim.'},
                {'url':'https://he.wikisource.org/wiki/פרוזה_(ביאליק)/אגדת_שלשה_וארבעה,_נוסח_שני','supports':'Source shares repeated peten final-sheva artifact; proposed explicit editorial repair.'},
            ],validation='Every raw flagged span checked; every proposal mark-only and individually contextualized; non-overlap and whole-file fixed-character preservation simulated. No corpus writes.')
(OUT/'structural-proposals.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'patch_count':len(patches),'files':len(grouped),'coverage':len(decisions),'dispositions':dict(counts)},ensure_ascii=False))
