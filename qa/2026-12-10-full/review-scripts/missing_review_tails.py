"""Exact, contextual mark-only proposals from the already annotated story tails."""
import json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'packages/nakdimon-train/src'))
sys.path.insert(0,str(OUT))
from nakdimon_train.data.annotations import render_annotations,fixed_text
from missing_teacher import annotation_rows
# All occurrences below were read in their surrounding story paragraphs. This is
# not a corpus-wide substitution table; the exact raw span and hash are retained.
changes={
1:{
'עֲלֵי הַקַּיִץ':('עָלִי הֵקִיץ','Ali awoke from sleep: personal name and hifil past, not leaves of summer.'),
'פֵּרַסְנוּ':('פָּרַסְנוּ','We sliced shavings from the explosive material: qal past.'),
'לְבִתְרוֹ':('לְבַתְּרוֹ','To cut the camel into pieces: piel infinitive with suffix.'),
'לַמּוּקָּשׁ':('לַמּוֹקֵשׁ','Above the mine: noun mine, not a passive participle.'),
'בִּפְנֵי':('בְּפָנַי','Ground struck my face: first-person possessive face, not before-of.'),
'בִּרְכֵּי':('בִּרְכַּי','Between my knees: first-person dual possessive.'),
'מִחוּצָה':('מְחוּצָה','The detonator box lay crushed beneath iron: passive feminine adjective.'),
'לִפְנֵי':('לְפָנַי','A body lay before me: first-person preposition.'),
'כְּוִויָּה':('כְּווּיָה','The upper half-body was scalded: passive feminine adjective, not a burn noun.'),
'דָּוִד':('דּוּד','Boiler of the locomotive, not David personal name.'),
'רַגְלַי':('רַגְלִי','Sole of my right foot: singular first-person possessive, not plural feet.'),
'כְּשֶׁרָאשֵׁי':('כְּשֶׁרֹאשִׁי','My head was spinning: singular possessive, not construct heads.'),
'וְאָמוּר':('וְאָמוֹר','Keep repeating aloud: infinitive absolute, not passive said.'),
'פֶּסֶל':('פַּסָּל','Models worthy of posing for a sculptor: agent noun, not statue.'),
'בִּגְדֵי':('בְּגָדַי','All my clothes were torn: first-person possessive, not construct clothes of.'),
'שְׁמָהּ':('שָׁמָּה','There the locomotive rolled: directional adverb, not her name.'),
'שֶׁלְּדָתוֹ':('שִׁלְדָּתוֹ','Its frame/chassis was twisted: skeleton/frame noun with possessive.'),
'מִרְוָוח':('מְרוּוָּח','Spacious luxury carriage: adjective meruvach, not interval noun.'),
'בְּאִשָּׁה':('בָּאשָׁה','Basha/Pasha title following Mehmet Jamal, not in-a-woman.'),
'שֶׁמֶן':('שָׁמֵן','A fat cleric: adjective, not oil.'),
'מִיפְלָח':('מִיפְלֶח','Same Mifleh personal name already explicitly pointed with segol in the source page.'),
'חָדַלְתְּ':('חֲדַלַת','Motionless figure: feminine construct adjective, not second-person past verb.'),
'וְאוּזַּר':('וְאוֹזֵר','Gathering courage repeatedly: active participle, not passive.'),
'שְׁלֹמֹה':('שְׁלֵמָה','One whole hour: feminine adjective, not Solomon.'),
'גָּמְלוּ':('גְּמַלּוֹ','Each took his camel: singular noun plus possessive, not plural verb.'),
'לְחַבֵּק':('לַחֲבַק','Bound to the saddle girth: noun construct, not infinitive embrace.'),
'מְבַשֵּׂר':('מִבְּשַׂר','A thigh from camel meat: from + construct meat, not announcing.'),
'אֲזָרֵק':('אַזְרַק','Return to Azraq: place name, not a malformed verb.'),
'בָּנִים':('בְּנִים','In a half-asleep state, נים ולא נים: preposition before Aramaic sleepy, not sons.'),
'לֶקַח':('לָקַח','Adhub took a rug: past verb, not a lesson.'),
'הִנִּיחוּ':('הִנִּיחוֹ','Having folded the rug he placed it on the saddle: singular verb plus object suffix.'),
},
2:{
"קוֹזַ'יְולֹק":("קוֹזְ'יוֹלֶק",'Same Polish Koziol(e)k name, explicitly pointed in original source title; no vowel on zayin or reversed final vowels.'),
'שֶׁנִּיעוּרוֹ':('שֶׁנִּיעוֹרוּ','The men awoke from their nap: plural finite verb, not noun with his-suffix.'),
'מְרַגֵּל':('מֵרֶגֶל','Rocking from foot to foot: from + foot, not spy.'),
'וְצִיוּוֹה':('וְצִיוָּוה','The commander ordered: final qamats, not holam on consonantal vav.'),
'מִכֵּיוָון':('מִכִּיוּוּן','From the direction of the meadow: direction noun, not since/because.'),
'נֵשֵׁב':('נָשַׁב','Moist air blew from the meadow: third-person past, not let-us-blow.'),
'לִבְנוֹת':('לְבָנוֹת','White scraps of paper: feminine plural adjective, not to-build.'),
'מֵחֶבְרַת':('מַחְבֶּרֶת','Paper of the lined notebook: notebook noun, not from-a-company.'),
'הָאִיּוּם':('הָאָיוֹם','The terrible fate: adjective, not the threat noun.'),
'שִׁחְרוּר':('שַׁחְרוּר','Soldier nickname Blackbird, same person as earlier in story; not release noun.'),
'שִׁכְבָתִי':('שָׁכַבְתִּי','I lay for a long time: first-person past, not my layer.'),
'צָמֵא':('צָמָא','Overcome by thirst: noun, not thirsty adjective.'),
'אַנָּס':('אָנַס','The soldier assaulted the girl: finite past verb, not agent noun.'),
'חֶרֶק':('חָרַק','The well lever creaked: past verb, not insect noun.'),
'וּלְעֵינֵי':('וּלְעֵינַי','Before my eyes: first-person possessive, not construct eyes of.'),
'וְשִׁבְתִי':('וְשַׁבְתִּי','I returned to the yard: first-person past, not my dwelling.'),
'צוֹוַחַת':('צַוְוחַת','The cry of the cranes: construct noun, not a malformed participle.'),
'הַקֶּשֶׁר':('הַקַּשָּׁר','The commander’s signalman arrived: person role, not connection.'),
'לָתֵת':('לְתַת','Ammunition for the submachine gun: prefixed compound תת המקלע, not infinitive give.'),
'בְּרָאשֵׁי':('בְּרֹאשִׁי','I shook my head: singular first-person possessive.'),
'רָאשֵׁי':('רֹאשִׁי','I turned my head: singular first-person possessive.'),
'הַמְּאוּזָּר':('הַמַּאוּזֶר','Mauser weapon name, not girded adjective.'),
'חֲשׂוּפַי':('חֲשׂוּפֵי','The bare-headed prisoners: construct plural adjective, not my-bare ones.'),
'בֵּטוֹן':('בְּטוֹן','Cartridges sang in one tone: preposition + tone, not concrete.'),
'עָצוּר':('עֲצוֹר','Command halt addressed to the advance force: imperative, not detained adjective.'),
'בִּידֵי':('בְּיָדִי','Silenced the ammunition with my hand: singular first-person possessive.'),
'מְכוּבָּד':('מִכּוֹבֶד','Horrified by the weight of the moment: from + weight, not respected adjective.'),
'קָנָה':('קְנֵה','The barrel of the pistol: construct noun, not bought verb.'),
'בְּרָקוֹ':('בָּרְקוּ','His teeth flashed: plural past verb, not his-lightning noun.'),
'בְּדַרְכֵי':('בְּדַרְכִּי','On my way back: singular first-person possessive.'),
'מִדַּי':('מַדֵּי','The discarded uniform of the officer: construct plural garment noun.'),
'לְאוֹת':('לֵאוּת','Without fatigue: weariness noun, not to-a-sign.'),
},
3:{'שֶׁרְבָבָה':('שִׁרְבְּבָה','She pursed her lips: piel feminine past.'),
   'הֲלָכָה':('הָלְכָה','The atmosphere was becoming darker: feminine past verb, not halakha noun.')}
}
records=[]
for i,mp in changes.items():
    d=json.loads((OUT/f'missing-document-{i}.json').read_text(encoding='utf-8'))
    s=(ROOT/'hebrew_diacritized'/d['path']).read_bytes().decode('utf-8')
    for before,(after,reason) in mp.items():
        after=render_annotations(before,annotation_rows(after))
        matches=list(re.finditer(r'(?<![\u0591-\u05c7\u05d0-\u05ea])'+re.escape(before)+r'(?![\u0591-\u05c7\u05d0-\u05ea])',s))
        assert matches,(i,before)
        for m in matches:
            if i==1 and ((before=='בִּפְנֵי' and m.start()!=11942) or (before=='לִפְנֵי' and m.start()!=12246)):
                continue  # Other occurrences are the correct unsuffixed preposition.
            # Only exact original annotated tokens; never candidates generated above.
            records.append({'id':f'missing-tail-{i}-{m.start()}', 'path':d['path'],'file_sha256':d['sha256'],
              'offset':m.start(),'end':m.end(),'before':before,'after':after,'reason':reason,
              'context':s[max(0,m.start()-120):m.end()+120], 'status':'reviewed_proposal_pending_independent_review',
              'review_scope':'Contextual sentence review of the already annotated story tail.'})
    targeted=[(r'עָלַי(?= רָאָה)', 'עָלִי','Ali saw me fall: proper name.'),
              (r'עָלַי(?= כָּעַס)', 'עָלִי','Ali was angry at me: first occurrence is the subject name.')] if i==1 else [(r'אַחֵר(?= כָּךְ)','אַחַר','Afterwards: preposition אחר, not adjective other.'),(r'אַחֵר(?= כַּף)','אַחַר','He felt for my hand: preposition אחר, not adjective other.') ] if i==2 else []
    for pat,after,reason in targeted:
        matches=list(re.finditer(pat,s)); assert matches,(i,pat)
        for m in matches:
            records.append({'id':f'missing-tail-{i}-{m.start()}', 'path':d['path'],'file_sha256':d['sha256'],
              'offset':m.start(),'end':m.end(),'before':m.group(),'after':render_annotations(m.group(),annotation_rows(after)),
              'reason':reason,'context':s[max(0,m.start()-120):m.end()+120],
              'status':'reviewed_proposal_pending_independent_review'})
(OUT/'missing-tail-proposals.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Tail proposals:',len(records))
