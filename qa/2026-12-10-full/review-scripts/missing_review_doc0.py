"""Contextual review of all eleven Doyle chunks; does not edit corpus text."""
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'packages/nakdimon-train/src'))
from nakdimon_train.data.annotations import render_annotations
sys.path.insert(0,str(Path(__file__).parent))
from missing_teacher import annotation_rows
OUT=Path(__file__).parent
d=json.loads((OUT/'missing-document-0.json').read_text(encoding='utf-8'))
source_url='https://shortstoryproject.com/stories/john-paul-finnegan-paltry-realist/'
names={
 'פיניגן':('פִינִיגֶן','Finnegan surname: initial /f/, not /p/; English source establishes name.'),
 'מהוליהד':('מֵהוֹלִיהֶד','From Holyhead, Welsh port: last syllable head, not had.'),
 'בהוליהד':('בְּהוֹלִיהֶד','In Holyhead, Welsh port: last syllable head, not had.'),
 'דבלין':('דַּבְּלִין','Dublin, with initial stop /d/.'),
 'פינסבורי':('פִינְסְבּוֹרִי','Finsbury Park: initial /f/, not /p/.'),
 'מהפלאסק':('מֵהַפְלַאסְק','Hip flask loanword: initial /f/ is not changed to /p/ by article.'),
 'הפלאסק':('הַפְלַאסְק','Hip flask loanword: initial /f/, not /p/.'),
 'רוב':('רוֹבּ','Narrator Rob, not majority; source Hebrew page explicitly points the final /b/.'),
 'לך':('לְךָ','Dialogue addresses male narrator Rob, explicitly identified and addressed as masculine elsewhere.'),
 'אלי':('אֵלַי','To me: first-person preposition, not construct gods.'),
 'ספרות':('סִפְרוּת','Literature is the subject of the speech, not digits.'),
 'הפרשות':('הַפְרָשׁוֹת','Scatological secretions, not the Torah portions.'),
 'אללהו':('אַלְלָהוּ','Quoted Arabic Allahu akbar; doubled lamed source spelling retained.'),
 'אכבר':('אַכְּבַּר','Quoted Arabic Allahu akbar: akbar, not Hebrew ekaber.'),
 'בקט':('בֶּקֶט','Samuel Beckett in the author list and later Joyce comparison.'),
 'בלומסדיי':('בְּלוּמְסְדֵּיי','Bloomsday event: final day /dei/, full doubled-yod spelling retained.'),
 'קונל':('קוֹנֶל','O’Connell Street in Dublin; surname Connell, not Conal.'),
 'דני':('דֶּנִי','Denny sausages brand, explicitly identified in the English original; not Dani personal name.'),
 'פינגוויניי':('פִּינְגְּוִוינֵיי','Penguins of corruption/hatred: construct plural, initial /p/ and medial /i/.'),
}
specific={
99:('בּוּרוּת','Limitless ignorance, not pits/holes; subsequent clause repeats the same concept.'),
2181:('מֵהַקְּלָאסִיצִזְם','Literary classicism loanword; mark the existing shorter spelling without inserting a yod.'),
4872:('הַשְׁמוֹקִי','Masculine singular attributive adjective agreeing with their heart; not construct plural.'),
5674:('לְהִיקָּווֹת','Foam began to collect: nifal infinitive; legacy normalizer corrupted qamats before vav.'),
6624:('שֶׁהוֹתַרְנוּ','The lives that we left behind: active hifil past, not passive we were allowed.'),
6710:('וְחוֹפָהּ','Britain’s coast fading behind them: coast plus feminine possessive suffix, not wedding canopy.'),
7025:('הַשְּׁנֵים','The twelfth volume: numeral shneim, not years.'),
7171:('בְּסֶבֶן','On Seven Sisters Road: English seven, not Hebrew soapmaker.'),
7419:('לַגִּינֶס','Into his Guinness: beer name has final /nes/, not /ns/.'),
7978:('הַסִּפְרוּתִיּוּת','Literariness itself: abstract noun with -ut, not feminine plural literary.'),
8969:('לְחָבֵר','Perfect for a practitioner/member of the school; English original confirms nominal agent, not infinitive compose.'),
9923:('סֶלִין','Writer Louis-Ferdinand Céline: /selin/, not /slein/.'),
9949:('מָארִינֶטִּי','Writer Marinetti: medial /netti/, not /niti/.'),
9973:('הַנְדְקֶה','Writer Handke: no possessive suffix or final /a/.'),
9980:('הַמְסוּן','Writer Hamsun: /hamsun/, not /hamason/.'),
9994:('זֶבָּאלְד','Writer Sebald: initial /ze/ and final consonant cluster.'),
10022:('בְּלַנְשׁוֹ','Writer Blanchot: initial /bl/ consonant cluster, not /bel/.'),
10036:('בּוֹלַנְיוֹ','Writer Bolaño: medial /la/ and palatal ny, not /lniyo/.'),
10046:('וֹרָאן','Final part of Cioran after tsadi-apostrophe: /oran/, not /uran/.'),
10059:('גּוֹמְבְּרוֹבִיץ','Writer Gombrowicz: final /vich/, not /bich/.'),
10210:('אֶלִיס','Writer Ellis: initial /e/, not /a/.'),
10224:('טִירְלְוֶול','Writer Thirlwell: final well, not wall.'),
10265:('פְרַאנְזֶן','Writer Franzen: initial /f/, not /p/.'),
11033:('הַגִּינְסְקִי','Invented drink Guinnskey (Guinness plus whiskey), consistently named elsewhere; no vowel before qof.'),
11100:('מָהֵן','He forgot to say what the reasons were: interrogative what-they-are, not from-them.'),
11205:('אַל','Title Never Trust a Christian: negative imperative particle, not preposition to.'),
12279:('בְּאַלָּה','Consciousness beating itself with a club: noun club, not with-these.'),
12950:('עִנְיְינָה','The initiative did not interest anyone: feminine past verb, not her matter with mappiq.'),
12965:('וְיָכוֹלְתָּ','And you could ignore it: second-person past verb, not ability noun.'),
13090:('בִּבְלוּמְסְדֵּיי','At Bloomsday: English name, no inserted vowel after mem, final day /dei/.'),
13134:('בַּנִּתְעָבוּת','In their vileness: abstract noun ending -ut, not feminine plural adjective.'),
13263:('סְפוֹג','Joyce is a sponge for absorbing tourists/money: noun, not adjective soaked.'),
13645:('מֵהַקְּרָבַיִים','Laughter from the guts: viscera dual noun, not military adjectives.'),
13871:('לְמַסְחֵר','Decided to commercialize the event: verb, not noun commerce.'),
14089:('הַיַּאנְקִים','The Yankees: definite article and English Yankee plural, not hataph-patach plus ank-eim.'),
14374:('שֶׁהַפִיאָסְקוֹ','The fiasco: English/Italian loan ending /sko/, initial /f/, not /piaseku/.'),
15424:('מִסֵּפֶר','Imitating characters from a book: from + book, not number.'),
15465:('כַּוָּונָה','Without intending to read: qamats of kavana was corrupted by legacy normalizer.'),
15551:('פּוֹטֶר','Harry Potter, not the Hebrew participle firing/dismissing.'),
16686:('וְתַאֲוָוה','Passion/lust: qamats of ta’ava was corrupted by legacy normalizer.'),
16746:('מְחוּרְבָּנוֹת','Damned sausages: feminine plural adjective, not a spurious from-prefix.'),
20838:('וּמְרוּפָּשׁ','Muddied/filthy person: pual adjective, not from-a-smeareR parse.'),
20865:('תָּשִׁים','Your powers are exhausted: plural adjective from tash with shin, not put with sin.'),
}
overrides=[]
for p in d['proposals']:
    change=specific.get(p['offset']) or names.get(p['before'])
    if not change: continue
    after,reason=change
    after=render_annotations(p['before'],annotation_rows(after))
    if after==p['after']: continue
    overrides.append({**{k:p[k] for k in ['id','path','file_sha256','offset','end','before','context']},
                      'teacher_after':p['after'],'after':after,'reason':reason})
additions=[]; expected=[]
new={7183:('רוֹאְד','Road in Seven Sisters Road; source Hebrew page explicitly supplies this pronunciation.'),
     10258:('דַּאיֶיר','Writer Geoff Dyer in the list of contemporary authors; both source yods retained.'),
     10671:('לְמוֹ','To publishers: initial fragment of pronounced molim acronym.'),
     10675:('לִים','Publishers: plural ending of pronounced molim acronym.'),
     10773:('הַמּוֹ','The publishers: initial fragment of pronounced molim acronym.'),
     10777:('לִים','Publishers: plural ending of pronounced molim acronym.')}
for p in d['unresolved']:
    if p['offset'] in new:
        after,reason=new[p['offset']]
        additions.append({**p,'after':render_annotations(p['before'],annotation_rows(after)),
                          'reason':reason,'status':'reviewed_proposal_pending_independent_review'})
    else:
        assert p['before'] in {'ג','צ','דפ','ק'},p
        reason='Consonantal apostrophe fragment in John/Joyce/Cioran; following fragment carries the vowel, so no vowel belongs here.' if p['before'] in {'ג','צ'} else 'Root notation דפ״ק quoted as spelling/abbreviation; not an ordinary lexical word to vocalize.'
        expected.append({'id':p['id'],'offset':p['offset'],'before':p['before'],'reason':reason})
uncertain=[]
uncertainty={3147:'Source לכך כך appears to contain a base-letter error (intended לכל כך); cannot repair by marks alone.',
10824:'Source אלא שמעוררים appears to use aleph in place of intended he in אלה; mark-only repair cannot restore intended relative phrase.',
14857:'Source בלומדסדיי has an extra dalet compared with Bloomsday throughout the story; no faithful mark-only repair.',
7164:'Pub name is Twelve Pins in the original; Hebrew פיינס has an unusual doubled-yod spelling that could be rendered פִּיינְס but requires independent adjudication.',
9285:'Repeated Twelve Pins pub name; same unusual פיינס spelling requires independent adjudication.',
10029:'Burroughs surname is established, but source בורוז and teacher בּוּרוֹז need a Hebrew transcription convention decision.'}
for p in d['proposals']:
    if p['offset'] in uncertainty:
        uncertain.append({**{k:p[k] for k in ['id','offset','before','context']},'teacher_after':p['after'],'reason':uncertainty[p['offset']]})
report={'document_index':0,'path':d['path'],'file_sha256':d['sha256'],
 'reviewed_chunks':list(range(11)),'reviewed_lines':[1,len(d['coverage'])],
 'review_scope':'Read every sentence in all eleven rendered chunks; all source text originally unannotated. Every proposed word reviewed in context, with named and lexical exceptions below.',
 'coverage':d['coverage'],'teacher_proposals_reviewed':len(d['proposals']),
 'candidate_overrides':overrides,'additional_proposals':additions,'reviewed_expected_unmarked':expected,
 'uncertain':uncertain,'sources':[source_url,'https://shortstoryproject.com/he/סיפורים/גון-פול-פיניגן-ריאליסט-בזוי/','https://milog.co.il/עניינה'],
 'corpus_edited':False,'independent_review_required':True}
(OUT/'missing-review-doc0.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'teacher_candidates_reviewed':len(d['proposals']),'overrides':len(overrides),'additions':len(additions),'correctly_unmarked':len(expected),'uncertain':len(uncertain)},indent=2))
