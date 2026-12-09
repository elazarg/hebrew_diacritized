"""Rebuild exact-span proposals for the independently reviewed extra domains.

Input hashes and offsets bind to raw UTF-8 working-file bytes, including CRLF;
neither source text nor base letters are normalized. Corpus is never written.
"""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from research.corpus_quality.full_pass_review import build_proposals, groups

DECISIONS = []
CONTEXT_GROUPS = set()
NOTES = {}

def add(group, occurrences, after, reason):
    gid = f'variant-{group:05d}'
    CONTEXT_GROUPS.add(gid)
    DECISIONS.append({'ids': [f'{gid}-{i:04d}' for i in occurrences], 'after': after, 'reason': reason})

def retain(group, reason):
    gid = f'variant-{group:05d}'
    CONTEXT_GROUPS.add(gid)
    NOTES[gid] = reason

# Every law occurrence was read, including the unchanged homonyms.
CONTEXT_GROUPS.update(f'variant-{i:05d}' for i in range(1620, 1631))
add(1622, [0], 'חֲבֵר', 'Member of that Knesset is a construct noun, not the past-tense verb joined.')
add(1624, [0, 1], 'אִם', 'Conditional or alternative if in both legal clauses, not the noun mother.')
add(1626, [0], 'לַכְּנֶסֶת', 'Candidates for the Knesset; the named definite parliamentary body is intended.')
add(1629, [0], 'אַחֵר', 'Another nearby date modifying מועד, not the preposition after.')
add(1630, [0, 1], 'מִי', 'Whoever ceases to be a Knesset member; interrogative/relative pronoun, not waters of.')

# Poetry: retain legitimate nautical אני, pausal forms, and holam placement.
retain(3374, 'All four occurrences are אֳנִי, a ship, in the sailing poem; not the pronoun I.')
add(3376, [0], 'כִּי', 'Conjunction כי follows consonant-final מובן; initial kaf lacks its dagesh.')
add(3378, [0, 1], 'גַּם', 'Clause/speech-initial גם in modern children’s poetry lacks initial gimel dagesh.')
retain(3379, 'Poetic גם with qamats is not sufficiently established as erroneous to replace.')
add(3382, [0], 'שֶׁלִּי', 'Possessive my in לבית שלי; the lamed dagesh is missing.')
add(3383, [0], 'שָׂמֵחַ', 'Title סרטן שמח; the sin has an extraneous dagesh, with preceding consonant-final noun.')
add(3384, [0], 'שָׂמֵחַ', 'אני שמח להצטרף אליכם: happy has final furtive patah, not hiriq.')
add(3388, [0], 'בָּהּ', 'Sowing carrots in the garden: feminine pronominal בה requires mappiq.')
retain(3389, 'בו refers to the future day; the holam placement on bet before full-spelling vav is retained.')

# Contemporary religious prose; homonyms and construct forms were read in context.
add(8511, [0], 'אַתְּ', 'איזו כיתה את addressed to a girl; feminine pronoun, not the object marker.')
add(8514, [0, 1], 'שַׁבָּת', 'Sabbath in לקראת שבת / או שבת בר מצוה has an extraneous initial shin dagesh.')
retain(8515, 'שבת שלום permits a construct reading; do not impose absolute-form qamats.')
add(8516, [0], 'שַׁבָּת', 'לחלל שבת לצורך יולדת: noun Sabbath, not the verb ceased.')
add(8517, [0], 'הֲשָׁבַת', 'השבת אבדה is the returning of lost property, not the Sabbath.')
add(8518, [0], 'וְגַם', 'Conjoined וגם in modern prose; the gimel dagesh after vocalized vav is extraneous.')
add(8520, [0, 1], 'שֶׁלִּי', 'Possessive my; missing lamed dagesh in each reviewed context.')
add(8521, [0, 1], 'שֶׁלָּנוּ', 'Possessive our; missing lamed dagesh in each reviewed context.')
retain(8522, 'Clause-final הרב with qamats is a valid pausal form.')
add(8525, [0, 1], 'אוֹתָהּ', 'Feminine direct-object pronoun referring to the booklet / Sabbath needs mappiq.')
retain(8526, 'הלה refers to that man, not the personal name Hila.')
add(8527, [0], 'שֶׁהוּא', 'Relative שהוא is missing the shin dot.')
add(8528, [0], 'שֶׁלָּהּ', 'Possessive her is missing lamed dagesh.')
add(8529, [0], 'שֶׁלָּהּ', 'Possessive her is missing shin dot and final mappiq.')
retain(8530, 'לא יוותר על התנאי is waive the condition, a valid verb, not more.')
add(8531, [0, 1], 'שֶׁלֹּא', 'Relative שלא lacks the lamed dagesh in both reviewed contexts.')

# Biblical canonical forms were screened as Biblical forms, not modernized.
add(6, [0], 'אֹשֶׁר', 'חיי אשר is a life of happiness; restore the missing holam, not the relative אשר.')
add(16, [0], 'וַיֹּאמֶר', 'Narrative he said; segol is displaced from mem onto the quiescent aleph.')
add(19, [0, 1], 'וְלֹא', 'Prayer negation ולא lacks holam in both reviewed phrases.')
add(61, [0], 'הָיָה', 'זה היה אליהו: past was, missing first he qamats.')
add(90, [0], 'יַעֲקֹב', 'קדוש יעקב names Jacob; missing qof holam.')
add(111, [0], 'וַיֵּלֶךְ', 'Narrative וילך העלם; missing lamed segol.')
add(112, [0], 'וַיֵּלֶךְ', 'וילך מסחרה הלך וגדל uses the ordinary narrative verb; yod segol is erroneous.')
add(136, [0], 'וַתֹּאמֶר', 'Narrative ותאמר לו אמו is missing holam.')
add(164, [0], 'הָיוּ', 'היה היו איש ואשה: plural היו lacks shuruq.')
add(166, [0], 'מִמֶּנּוּ', 'ויבקש ממנו רשיון: from him, with missing nun dagesh.')
add(199, [0], 'הַקֹּדֶשׁ', 'עיר הקדש in the prayer lacks the noun’s holam.')
add(217, [0], 'הָאִשָּׁה', 'The woman in the narrative lacks a shin dot.')
add(250, [0, 1, 2], 'שְׁלֹשָׁה', 'Three sons / poor men / bridegrooms: each numeral lacks holam.')
add(281, [0], 'נְחֹשֶׁת', 'אגורת נחשת: copper lacks holam.')
add(285, [0], 'שְׁלֹשֶׁת', 'שלשת החתנים: construct numeral three lacks holam.')
add(303, [0], 'אוֹתָהּ', 'תתן אותה לי לאשה: feminine object pronoun lacks mappiq.')
add(400, [0], 'וַיִּשָּׂא', 'וישא עיניו narrative singular lifted lacks assimilated nun dagesh in sin.')
add(465, [0], 'שֵׁנִית', 'הילד שנית: initial shin dagesh is extraneous after consonant-final הילד.')

# All occurrences enumerated below were individually read in the displayed
# contexts. The target is explicitly recorded, never inferred from frequency.
DATA_DECISIONS = '''
619|0 1 2|לוֹ|Indirect-object לו in the dialogue lacks holam.
620|0|לוֹ|אמרה לו: masculine indirect-object pronoun, holam not qamats.
623|0|אַתְּ|את מגרשת addresses a woman; feminine you.
624|0|אַתְּ|את לכי addresses the woman; feminine you.
625|0|אֶת|Object marker before פצעיו has an extraneous tav segol.
627|0|אַתְּ|הניאי אותו מזה את addresses a woman; final sheva is missing.
628|0|אֶת|שגרה את משרת האכסניה: direct-object marker.
632|0 1|עַל|Preposition onto the neck / upon her head, patah not segol.
633|0 1|עַל|Preposition על has an extraneous final lamed patah.
636|0|עַל|ישבו על הכסאות: completely unmarked preposition.
639|0 1 2 3 4|אָמַר|Narrative said; mem vowel missing and aleph vowel incorrect.
640|0|אָמַר|Narrative said has an extraneous resh patah.
645|0 1|אֹמַר|אם אמר לעשות / אם אמר בשביל: first-person future say, not past said.
646|0|אָמַר|Narrative אמר המלך is unmarked.
648|0|זֶה|Demonstrative this has an extraneous he segol.
649|0|זֶה|וכיצד זה: unmarked demonstrative.
652|0|לֹא|לא יכול המשנה: negative, misplaced dagesh in place of holam.
654|0 1|הוּא|Masculine pronoun lacks shuruq in each context.
656|0|אוֹתוֹ|Object pronoun has two adjacent redundant holams.
657|0|אוֹתוֹ|וקרא אותו: object pronoun lacks final holam.
658|0|אוֹתוֹ|וברך אותו: masculine object pronoun, final holam not shuruq.
664|0 1 2 3 4 5|לָהּ|Feminine indirect-object pronoun lacks mappiq in each occurrence.
665|0|לָהּ|רשות לה: feminine pronoun has hiriq in place of mappiq.
668|0 1|וְלֹא|Conjoined negative has misplaced dagesh instead of holam.
669|0|וְלֹא|Conjoined negative has holam displaced onto aleph.
671|0|וְלֹא|Conjoined negative lacks vav sheva.
673|0|לִי|הגידה לי: hiriq displaced from lamed onto yod.
677|0|כִּי|Causal conjunction כי with erroneous tsere.
678|0 1 2 3 4 5 6 7 8 9 10 11 12|שֶׁל|Possessive של lacks shin dot in each reviewed occurrence.
679|0|שֶׁל|אביה של חסן: possessive של has wrong vowel.
681|0 1|הָיָה|Past was has patah instead of qamats on yod.
684|0|וְאָמַר|Narrative and said lacks mem vowel and has wrong aleph vowel.
689|0|וֶאֱמֹר|Quoted imperative say peace; holam displaced from mem onto resh.
691|0 1|וְאָמַר|Narrative and said lacks conjunction sheva.
692|0|הַמֶּלֶךְ|The king: multiple displaced vowels/dagesh corrupt the noun.
693|0|הַמֶּלֶךְ|The king has an extraneous lamed dagesh.
695|0|אֲנִי|First-person I has tsere in place of hiriq.
697|0|אָמְרָה|Narrative she said has displaced and missing vowels.
699|0|אָמְרָה|Narrative she said has patah instead of mem sheva.
700|0|אָמְרָה|Narrative she said has displaced final qamats and missing sheva.
701|0|אָמְרָה|Narrative she said has displaced final qamats and missing sheva.
702|0|כָּךְ|על כך: demonstrative adverb has incorrect kaf vowel and missing final sheva.
704|0|כָּךְ|Narrative thus lacks final sheva.
705|0|כָּךְ|אחר כך: final qamats should be sheva.
706|0|כָּךְ|אחר כך: final dagesh should be sheva.
708|0|כָּךְ|עושה כך: initial dagesh and final sheva restored.
709|0|כָּךְ|כך וכך: initial qamats missing.
710|0|אֱלֹהִים|God: ordinary sheva in place of hataf segol.
711|0|אֱלֹהִים|God: he tsere in place of hiriq.
712|0 1 2 3 4 5 6|אֱלֹהִים|God in each narrative context; erroneous initial hataf patah.
713|0 1|אֱלֹהִים|God: initial segol in place of hataf segol.
714|0 1|אֱלֹהִים|God: missing initial hataf segol.
715|0|לָהֶם|אמר להם: plural indirect-object pronoun has wrong vowel.
719|0|אֶלָּא|Restrictive except/but; lamed segol is erroneous.
720|0 1 2 3|אֶלָּא|Restrictive except/but; missing lamed dagesh.
723|0|אֵין|Negative existential has an extraneous yod tsere.
728|0|וְהָיָה|Narrative and was lacks vav sheva.
731|0|אוֹתָהּ|Feminine object pronoun has an extraneous tav dagesh.
732|0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29|אוֹתָהּ|Feminine אותה lacks mappiq; every pronominal/demonstrative occurrence read.
733|0 1|אֲשֶׁר|Relative אשר has wrong initial hataf vowel.
736|0 1 2 3|אֹשֶׁר|All four passages mean happiness/fortune, not relative אשר; missing holam.
742|0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16|שֶׁלֹּא|Relative negative שלא lacks lamed dagesh in all reviewed occurrences.
743|0|שֶׁלֹּא|Relative negative שלא lacks holam.
744|0 1|שֶׁלֹּא|Relative negative שלא has displaced holam on aleph.
745|0 1|שֶׁלֹּא|Relative negative שלא lacks shin dot.
746|0|שֶׁלֹּא|Relative negative שלא lacks shin dot and lamed dagesh.
747|0|שֶׁלֹּא|Relative negative שלא lacks shin segol.
748|0 1|אִתָּהּ|With her, not masculine you; missing mappiq.
750|0|אַתָּה|Masculine you has an extraneous final he qamats.
752|0|עָלָיו|עליו הראיה: upon him, erroneous lamed patah.
753|0|אֵלָיו|הלך אליו: to him, erroneous lamed patah.
754|0|אֵלָיו|פנה אליו: to him, qamats displaced onto yod.
755|0|אֵלָיו|תעתק אליו תנועה: to it, initial segol in place of tsere.
757|0|אֱלֹהַּ|אין אלה בלתי אללה: deity, missing mappiq; not the demonstrative אלה.
759|0|אֵלֶּה|בתי שיר אלה: demonstrative these has extraneous final qamats.
760|0 1|אֵלֶּה|בתי שיר אלה: demonstrative these lacks lamed dagesh.
762|0|אֵלֶּה|מחלצות אלה: demonstrative these lacks initial tsere.
766|0|וְאוּלָם|Conjunction however lacks shuruq.
770|0|אַחֲרֵי|After an hour; wrong hataf vowel.
771|0|אַחֲרֵי|Cup after cup; misplaced/missing vowels.
772|0|אוֹ|Alternative or is unmarked.
773|0|אוֹ|Alternative or has qamats in place of holam.
774|0|וְאָמְרָה|Narrative and she said has misplaced/missing vowels.
775|0|וְאָמְרָה|Narrative and she said has an extraneous mappiq.
777|0 1|וְהוּא|Masculine pronoun shuruq displaced onto he.
778|0|וְהוּא|Masculine pronoun lacks shuruq.
782|0|יוֹתֵר|More than resemblance; holam in place of erroneous shuruq.
787|0 1|הַמִּשְׁנֶה|The vizier/deputy lacks shin dot.
788|0|וּמָה|Conjoined מה: remove invalid extra patah from shuruq; retain existing qamats.
792|0|וְאִם|Conditional if lacks its hiriq.
794|0|וְאִם|Concessive even if, not and a mother; restore conjunction and hiriq.
795|0|הַלַּיְלָה|The night has transposed lamed/yod vowels.
799|0|שֶׁכֵּן|כל שכן: shin dot misplaced as dagesh.
800|0|שֶׁכֵּן|Causal שכן lacks kaf dagesh.
801|0 1|שֶׁכֵּן|Causal שכן lacks shin dot.
805|0|הַזֶּה|Demonstrative this has zayin dagesh displaced onto he.
806|0 1|הַזֶּה|Demonstrative this has erroneous article qamats.
808|0 1|מִמֶּנּוּ|From him/it has final holam instead of shuruq.
809|0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16|מִמֶּנּוּ|From him/it lacks nun dagesh in each reviewed occurrence.
810|0|מִמֶּנּוּ|From the body: initial tsere in place of hiriq.
813|0|הַכַלִיף|Title caliph has missing/misplaced vowels; preserve the source’s rafe kaf convention.
816|0|אָמַרְתִּי|I said lacks tav dagesh after consonantal resh.
819|0|כְּמוֹ|Like/as lacks holam.
821|0|כְּמוֹ|Like/as lacks kaf sheva.
824|0|עִמּוֹ|נכנסו עמו: with him lacks initial hiriq.
825|0|עִמּוֹ|הולך עמו: with him lacks initial hiriq and mem dagesh.
826|0|שִׁיר|בתי שיר: song lacks shin dot.
827|0 1|שָׁמַעְתִּי|I heard has erroneous first-syllable patah.
828|0|שָׁמַעְתִּי|I heard lacks shin dot.
829|0|מֶלֶךְ|מלך התאוה: king, erroneous internal qamats.
840|0 1|רְשׁוּת|Permission/optional war: noun רשות has holam instead of shuruq.
841|0 1|רְשׁוּת|Permission lacks shin dot.
843|0 1|הָעוֹלָם|The world: article qamats before ayin.
845|0|שָׁעָה|That hour: missing shin dot.
846|0|לְפָנָיו|Before him: extraneous pe dagesh after vocalized lamed.
847|0|שֶׁאֵין|Relative negative שאין has sheva instead of segol.
849|0|שֶׁאֵין|Relative negative שאין has hiriq instead of tsere.
850|0|הַדָּבָר|The matter: erroneous article tsere.
854|0 1|אָמְרוּ|They said lacks mem sheva.
856|0|כַּאֲשֶׁר|As/when: incorrect prefix segol.
857|0|כַּאֲשֶׁר|As/when: extraneous internal shin dagesh.
859|0|הָיְתָה|Past feminine was has misplaced/missing vowels.
860|0|הָיְתָה|Past feminine was has yod qamats instead of sheva.
863|0|אֵלֶיהָ|To her: extraneous lamed dagesh.
864|0|אֵלֶיהָ|To her: lamed qamats should be segol.
866|0|יֵשׁ|Existential יש lacks shin dot.
868|0|וְעַל|Conjoined preposition lacks ayin patah.
871|0|עֲלֵיהֶם|About them: wrong lamed vowel.
872|0|עֲלֵיהֶם|Upon them: wrong initial ayin vowel.
873|0|הַמְּדִינָה|The state: extraneous dalet dagesh.
874|0|עָלֶיהָ|Mourning her: missing/misplaced pronominal vowels.
875|0|עָלֶיהָ|Upon her: qamats displaced from final he onto yod.
876|0|עָלֶיהָ|Upon it/her: extraneous final mappiq.
879|0|אֵלַי|Toward me: displaced extra vowels around lamed/yod.
880|0|אֵלַי|To me: extraneous final yod patah.
883|0|אֶפְשָׁר|Possible has extraneous final resh sheva.
884|0|אֶפְשָׁר|Possible has qamats displaced onto resh.
885|0|אֵצֶל|At: extraneous tsadi dagesh.
889|0|הַמַּאֲמִינִים|The believers: wrong aleph hataf vowel.
890|0 1|הַמַּאֲמִינִים|The believers: wrong mem vowel.
894|0|הַנַּעֲרָה|The girl: missing/incorrect unstressed vowels.
895|0|הַנַּעֲרָה|The girl: ayin hataf patah, not full patah.
897|0|יִהְיֶה|Future will be: final tsere in place of segol.
902|0|הָאָרֶץ|The land: missing resh segol.
904|0|שֶׁעָלָה|Relative rose: extraneous final he qamats.
905|0 1|שֶׁעָלָה|Relative rose: missing shin dot.
906|0 1 2 3|נְשִׂיא|נשיא המאמינים: title lacks sin dot.
909|0|נְשִׂיא|נשיא המאמינים: title lacks nun sheva.
910|0|הָיִיתִי|I was: erroneous tav qamats.
913|0 1 2|וּכְשֶׁהִגִּיעַ|When it arrived: relative prefix lacks shin dot.
915|0|יָמִים|Three days: extraneous second-yod hiriq.
916|0 1|כְּשֶׁשָּׁמַע|When he heard: missing shin dot and mem patah, wrong shin vowel.
917|0 1 2 3 4 5 6|כְּשֶׁשָּׁמַע|When he heard: second shin dot missing.
924|0|בַּשַּׁחַר|At dawn: missing shin dot.
926|0|הִרְגִּישָׁה|She sensed dawn: extraneous final he qamats.
927|0|הִרְגִּישָׁה|She sensed dawn: missing shin dot.
928|0|הַשִּׂיחָה|The conversation: sin dot, not shin dot.
929|0|הַשִּׂיחָה|The conversation: wrong het vowel.
930|0|וְאָמְרוּ|Narrative and they said: missing/misplaced vowels.
932|0|וְאָמְרוּ|Narrative and they said: missing mem sheva.
933|0|שֶׁנִּתְּנָה|Permission was given: misplaced dagesh belongs on tav, not relative shin.
934|0|שֶׁנִּתְּנָה|Permission was given: nun sheva should be hiriq.
935|0|שֶׁנִּתְּנָה|Permission was given: missing tav dagesh.
937|0 1 2 3 4|וְשָׁתְקָה|And she fell silent: missing shin dot.
941|0|אָבִיו|His father: missing/misplaced vowels.
942|0 1|עִמִּי|With me: missing mem dagesh.
946|0 1|הָאֱלֹהִים|God: wrong initial hataf vowel.
947|0|הָאֱלֹהִים|God: wrong initial hataf vowel.
948|0 1 2 3|הֶחָבֵר|The Kuzari’s interlocutor חבר: erroneous bet segol.
949|0|הֶחָבֵר|The Kuzari’s interlocutor חבר: missing article vowel and wrong het vowel.
952|0|הַכּוּזָרִי|The Kuzari: hiriq displaced from resh onto yod.
955|0|שָׁלוֹם|Greeting peace: missing shin dot.
956|0|הָעִנְיָן|The matter: article qamats before ayin.
957|0|מִשּׁוּם|משום מה: missing shin dagesh.
959|0|שְׁתֵּי|Two ounces: missing shin dot.
960|0|שְׁתֵּי|Two dogs: shin sheva, not tsere.
963|0|בְּאֹשֶׁר|בעוד הם באשר ולבם בדוח: in happiness, not the conjunction באשר.
964|0 1|בַּאֲשֶׁר|As for: missing shin dot.
965|0|בַּאֲשֶׁר|Relative באשר: wrong hataf vowel.
'''
DATA_DECISIONS += '''
972|0|שֶׁהִיא|Relative שהיא is missing segol.
974|0|צִוָּה|The king commanded; vowels and dagesh are displaced.
977|0|הַבַּיִת|The house: bet segol should be patah.
978|0|הַבַּיִת|The house: extraneous yod dagesh.
982|0 1 2|אֵינִי|I am not: hiriq displaced from nun onto first yod.
983|0|וְצִוָּה|And he commanded: displaced vowels and dagesh.
989|0|וַהֲרֵי|והרי אתה הוא: missing/misplaced vowels in discourse particle.
992|0|אָנוּ|We: shuruq dot displaced onto nun.
993|0 1 2 3 4 5 6 7 8 9 10 11 12|עִמָּהּ|With her/it: missing mappiq in every context, including grammatical description.
994|0|עִמָּהּ|With her: missing mem dagesh.
1000|0|יוֹשֵׁב|Sitting: missing shin dot.
1002|0|מַשֶּׁהוּ|Something: missing shuruq.
1003|0 1 2|מַשֶּׁהוּ|Something: missing shin dot.
1004|0 1 2|מַשֶּׁהוּ|Something: missing shin dagesh.
1005|0 1 2|הַזֹּאת|This: holam displaced onto aleph.
1006|0|הַהוּא|That: shuruq in place of erroneous holam.
1007|0|לְכָל|To each witness: incorrect kaf patah.
1019|0|יִתְעַלֶּה|God be exalted: missing lamed dagesh.
1020|0|יִתְעַלֶּה|God be exalted: wrong lamed vowel and missing dagesh.
1021|0|יִתְעַלֶּה|God be exalted: missing initial hiriq.
1023|0|לֵאלֹהִים|To God: wrong he vowel; preserve contracted prefix.
1028|0|הַבֹּקֶר|Breakfast: missing bet dagesh.
1029|0|הַבֹּקֶר|Breakfast: misplaced article, holam, segol and dagesh.
1030|0|אֵיזֶה|Which: zayin holam should be segol.
1031|0|הַכֹּל|Everyone: extraneous final lamed holam.
1033|0|שׁוּם|Any maidservant: shuruq, not holam.
1034|0|אַחֲרָיו|After it: first two vowels transposed.
1035|0|אַחֲרָיו|Looking for him: missing/misplaced suffix vowels.
1037|0|בְּבָתֵּי|In verses: second bet tsere should be qamats.
1038|0|בְּבָתֵּי|In verses: missing tav dagesh.
1040|0|בְבָתֵּי|In verses: restore missing tav dagesh, preserve initial rafe after קולו.
1041|0|בְּבָתֵּי|In verses: multiple displaced marks.
1042|0|מֵחֲמַת|Because of: initial hiriq should be tsere.
1043|0|מֵחֲמַת|Because of illness: initial segol should be tsere.
1044|0|מֵאוֹת|Four hundred: mem sheva should be tsere.
1045|0|מִמַּה|From what: missing second mem dagesh.
1047|0|מִמַּה|From what: incorrect initial tsere.
1049|0 1 2 3 4 5|הַסּוֹחֲרִים|The merchants: reduced het vowel in each unstressed plural noun.
1052|0|שֶׁלּוֹ|Possessive his: missing lamed dagesh.
1055|0 1 2 3 4 5 6 7|מִמֶּנִּי|From me: missing nun dagesh in each reviewed occurrence.
1056|0|מִמֶּנִּי|From me: missing nun hiriq.
1058|0|וְנָשָׂא|He raised his voice: missing sin qamats.
1061|0|הָאֱלֹהִי|Divine: wrong aleph hataf vowel.
1066|0|הַשֵּׁד|The demon: missing shin dot.
1073|0|דַּע|Imperative know: extraneous ayin patah.
1077|0|בְּוַדַּאי|Certainly: missing dalet dagesh.
1078|0|בְּוַדַּאי|Certainly: dalet qamats should be patah.
1079|0|הָאֱמֶת|Truth: article holam should be qamats.
1081|0|נִגַּשׁ|He approached: missing shin dot.
1086|0|אִשָּׁה|That woman: extraneous final mappiq.
1087|0|אִשָּׁה|A woman: missing shin dot.
1088|0 1 2|אִשָּׁה|Woman: missing shin dagesh in each occurrence.
1089|0|הֲרֵינִי|Here I am: extraneous final yod patah.
1090|0|הֲרֵינִי|Here I am: initial he requires hataf patah.
1092|0|כְּשֶׁרָאָה|When he saw her: extraneous final he qamats.
1093|0|כְּשֶׁרָאָה|When the caliph saw her: qamats displaced from aleph onto he.
1094|0|כְּשֶׁרָאָה|When he saw them: missing shin dot.
1095|0|תְּפִילָּה|Prayer: missing lamed dagesh; preserve full-spelling yod.
1096|0 1 2 3 4 5 6 7|הֲלֹא|Interrogative הלא: dagesh printed in place of holam in each occurrence.
1097|0 1|צָרִיךְ|Need: resh sheva should be hiriq.
1098|0|אֲנַחְנוּ|We: wrong aleph hataf vowel.
1103|0|שֶׁהָיְתָה|Relative she was: shin dot displaced as dagesh.
1104|0 1|שֶׁהָיְתָה|Relative she was: missing shin dot.
1105|0 1|אַבּוּ|Arabic abu in a patronymic: missing initial vowel, without changing the name.
1115|0|הָאֲנָשִׁים|The people: reduced aleph vowel rather than full patah.
1116|0|הַתּוֹרָה|The Torah: wrong article qamats.
1123|0|שֶׁאֵינוֹ|Relative he is not: missing shin dot.
1124|0|וְהָיִיתִי|And I became: wrong tav vowel.
1129|0|תָּמִיד|Always: initial qamats, not patah.
1130|0|תָמִיד|Always: initial qamats, preserving initial rafe after בהנהגתו.
1132|0|הָאִישׁ|The man: missing shin dot.
1134|0|הַמַּסִּיק|The stoker: missing samekh dagesh.
1137|0|הַשֵּׂכֶל|Intellect: sin dot, not shin dot.
1138|0|אֶצְלִי|At my place: extraneous final yod hiriq.
1139|0|אֶצְלִי|I have a daughter: lamed hiriq, not segol.
1140|0 1 2 3|יִתֵּן|Will give: tav tsere rather than segol.
1142|0 1|אַחֶרֶת|Another: initial full patah, not hataf.
1145|0|הָהֵם|Those: final he tsere, not segol.
1146|0|הַשֶּׁמֶשׁ|The sun: missing shin dot.
1153|0 1|קוֹלָהּ|Her voice: missing mappiq.
1157|0|וְאֶחָד|And one: incorrect aleph hiriq.
1161|0|הַמַּעֲשֶׂה|The deed: incorrect ayin hataf vowel.
1162|0 1|וּבֵין|And between: conjunction shuruq before bet.
1163|0|וּבֵין|And between: displaced tsere and shuruq.
1164|0|וּבֵין|And between: extraneous bet dagesh after shuruq.
1165|0|וּבֵין|And between: missing shuruq.
1170|0 1|אַחָיו|His brothers, plural in both passages; not singular אחיו suggested by frequency.
1172|0|הַנֶּפֶשׁ|The soul: pe vowel should be segol.
1178|0|שֶׁהִגִּיעוּ|Where they arrived: relative shin segol, not qamats.
1181|0|הַגָּדוֹל|The great house: wrong article qamats.
1182|0|הָעַלְמָה|The young woman: extraneous mem dagesh.
1183|0|הָעַלְמָה|The young woman: missing article qamats.
1189|0 1|תֵּן|Imperative give: tsere rather than segol.
1191|0|וְהָלְכָה|And she went: first two verb vowels transposed.
1198|0|הַמּוֹשֵׁל|The governor: missing shin dot.
1200|0|מֵאַחַר|Since: aleph full patah after vocalized prefix.
1203|0|מֶשֶׁךְ|Duration of four months: missing shin segol.
1207|0|וְאִתָּהּ|With her a piece of cloth: feminine pronoun lacks mappiq.
1215|0|לָלֶכֶת|To go: missing/misplaced vowels.
1218|0|וּבְעוֹד|While: shuruq/sheva/holam displaced.
1220|0|לְכָךְ|Permission for that: missing final sheva.
1223|0|הָאֵלֶּה|These: missing lamed dagesh.
1224|0|הָאֵלֶּה|These: lamed segol, not qamats.
1225|0|הָאֵלֶּה|These: aleph tsere, not segol.
1229|0|וְנָשַׁק|And kissed: missing shin dot.
1232|0|הַנָּשִׁים|The women: missing shin dot.
1234|0|בְּיוֹתֵר|Most: tsere displaced from tav onto resh.
1236|0|הַבּוֹרֵא|The creator: resh tsere, not segol.
1238|0|שֶׁאִם|Relative conditional if: shin segol, not sheva.
1240|0|שֶׁאִם|Relative conditional if: missing shin segol and wrong aleph vowel.
1241|0 1 2|אֵינֶנּוּ|Masculine he/it is not: missing final nun dagesh.
1242|0|אֵינֶנּוּ|מעשך איננו רצוי: masculine it is not, erroneous nun qamats.
1243|0|יְכוֹלִים|They could: initial reduced sheva in the plural.
1244|0|לְפָנֶיךָ|A woman describes her skill to her male interlocutor; final masculine suffix qamats.
1245|0|לְפָנֶיךָ|Before you addressed to a man: final kaf dagesh in place of qamats.
1248|0|חַיִּים|Life: missing yod dagesh.
1253|0 1|הָאַרְמוֹן|The palace: article qamats before aleph.
1255|0|וְנַעֲשָׂה|He became sultan: incorrect conjunction and final vowel.
1258|0|לִקְרָאתוֹ|To greet him: misplaced hiriq/qamats/sheva.
1260|0|הַהִיא|That misfortune: article patah.
1262|0|וּנְשָׂאָהּ|He married her lawfully: feminine object suffix needs mappiq; preserve active verb rather than dominant she carried.
1264|0|וְאַחֲרֵי|And after: hataf patah under het.
1266|0|וְאַחֲרֵי|And after: missing/misplaced het and resh vowels.
1267|0|וְאַחֲרֵי|And after: hataf patah under het.
1270|0|לְבַקֵּשׁ|To seek: missing qof dagesh and shin dot.
1272|0|הִגִּיעַ|Arrived: furtive patah displaced onto yod.
1273|0|וְיִהְיֶה|And it will become: extraneous yod dagesh after conjunction.
1276|0|כְּשֶׁגָּמַר|When he finished: missing shin dot.
1277|0|כְּשֶׁהִגִּיעַ|When morning arrived: missing shin dot.
1279|0|אוֹהֵב|Loves her: misplaced holam and tsere.
1284|0 1|נֶפֶשׁ|Soul: missing shin dot.
1289|0|עֲשֶׂרֶת|Ten commandments: wrong initial hataf vowel.
1292|0|לְפָנֶיהָ|Before her: missing final qamats.
1295|0|אֶצְלָהּ|At her place: missing mappiq.
1296|0|אֶצְלָהּ|At her place: initial segol, not patah.
1297|0 1|אֵשֶׁת|Wife of: missing shin dot.
1298|0|הַבָּחוּר|The young man: missing bet dagesh after article.
1306|0|הַתֵּבָה|The chest: article patah, not qamats.
1307|0|זוּלַת|Except: misplaced patah and missing lamed vowel.
1315|0|מְבַקֶּשֶׁת|She requests: missing qof dagesh.
1317|0|כְּשֶׁרָאֲתָה|When she saw him: reduced aleph vowel.
1319|0|פְּלוֹנִי|So-and-so: extraneous final yod dagesh.
1322|0|שֶׁהַמֶּלֶךְ|Relative the king: missing shin vowel and dot.
1323|0|שִׁפְחָה|Maidservant: missing shin dot.
1329|0 1|הַשַּׁחַר|The dawn: missing shin dot.
1330|0|וְעַכְשָׁו|And now: kaf sheva, not segol.
1331|0|חֲמִשִּׁים|Fifty: missing shin dot.
1332|0|חֲמִשִּׁים|Fifty: mem hiriq, not patah.
1333|0|מֵאִתָּנוּ|From us: missing aleph hiriq.
1335|0|סִבָּה|Cause: qamats displaced onto he.
1337|0|וְאֶפְשָׁר|And possible: qamats displaced onto resh.
1339|0|וְכִי|And that: conjunction sheva before a vocalized kaf.
1343|0 1|הַכֹּחַ|The power: missing furtive patah.
1345|0|לִקְבֹּל|She began to complain against him; restore missing holam, not לקבל receive.
1355|0|שֶׁהָיִיתִי|Relative I was: shin segol, not qamats.
1358|0|וְאֵלֶּה|And these: missing lamed dagesh.
1361|0 1|וַאֲפִלּוּ|And even: missing lamed dagesh.
1362|0|וַאֲפִלּוּ|And even: missing pe hiriq.
1363|0 1|וּמִמַּה|And from what: missing second mem dagesh.
1364|0 1|יִשְׁתַּבַּח|May he be praised: missing bet dagesh.
1365|0|יִשְׁתַּבַּח|May he be praised: missing shin dot.
1366|0|אֲחֵרִים|Other things: initial reduced hataf patah.
1369|0|יָדַעְתִּי|I knew: missing tav dagesh.
1372|0|אִשְׁתִּי|My wife: extraneous shin dagesh.
1373|0|אִשְׁתִּי|My wife: missing tav dagesh.
1374|0|הוֹסִיף|He added: hiriq displaced onto yod.
1375|0|הַחֶדֶר|The room: erroneous article and het vowels.
1378|0|וְעִמּוֹ|And with him: missing mem dagesh.
1385|0|הַשְּׁנִיָּה|The second: missing shin dot.
1391|0|כְּשֶׁהֵם|When they: missing shin dot.
1398|0|הַדִּבּוּר|Speech: dalet hiriq, not sheva.
1400|0|הוֹצִיא|He excluded them: active hifil holam, not shuruq.
1405|0|לִבָּהּ|Her heart: missing mappiq.
1411|0|הִנִּיחַ|He left money: nun hiriq, not sheva.
1412|0|הִנִּיחַ|He placed his head: missing nun dagesh.
1413|0|הִנִּיחַ|He reassured him: initial hiriq and nun dagesh.
1414|0|וּבָכָה|And wept: conjunction shuruq before bet.
1416|0|וּבָכָה|And wept: kaf qamats, not patah.
1417|0|חֲכָמִים|Sages: reduced het hataf patah.
1420|0|מַלְכוּת|Royal decree: missing shuruq.
1421|0|נִכְנְסוּ|They entered: transposed initial vowels.
1422|0|סוֹד|Secret: holam, not shuruq.
1426|0|הַיֹּפִי|Beauty: missing holam.
1428|0|הַמַּאֲכָלִים|The foods: wrong first mem vowel.
1429|0|הַמַּאֲכָלִים|The foods: several misplaced/missing vowels and dagesh.
1430|0|הֶעָנִי|The poor man: erroneous ayin hataf segol.
1436|0|וְעָשׂוּ|And they did so: missing sin dot.
1438|0|מִצַּד|From the governor: mem hiriq, not patah.
1442|0|אַלְמַאֲמוּן|Al-Ma’mun: remove redundant mem hataf immediately before shuruq; preserve all other name marks.
1447|0|וְנִכְנְסָה|And she entered: misplaced/missing verb vowels.
1448|0|וְנִכְנְסָה|And she entered: misplaced/missing nun/samekh vowels.
1457|0|הַכֹּחוֹת|The powers: article patah, not segol.
1458|0|הָעֶלְיוֹן|The highest: missing lamed sheva.
1460|0|הַשָּׂרִים|The ministers: missing sin dagesh.
1461|0|הַתְּפִלָּה|The prayer: missing lamed dagesh.
1462|0|וְיָדַעְתִּי|And I knew: initial yod qamats, not patah.
1463|0|חוֹשֵׁשׁ|I fear: missing first shin dot.
1464|0 1|יָדַיִם|רחב ידים: hands, first yod qamats.
1465|0|כְּשֶׁשָּׁמַעְתִּי|When I heard: missing tav dagesh.
1468|0 1|אֲפִלּוּ|Even: missing lamed dagesh.
1469|0|הָאֲבָנִים|The precious stones: reduced aleph hataf patah.
1471|0 1|הַמִּצְרִי|The Egyptian: extraneous tsadi dagesh.
1472|0|יָדָהּ|By her: erroneous yod and dalet vowels.
1473|0|יָדָהּ|By her: mappiq displaced onto dalet.
1474|0|לְצִדּוֹ|Beside him: wrong prefix hiriq and extraneous tsadi dagesh.
1477|0|נָתַתִּי|I gave: final tav hiriq, not sheva.
1478|0|עִמָּנוּ|With us: missing mem qamats.
1479|0|שֶׁלָּהּ|Her: missing lamed dagesh.
1488|0|חֲלִיפַת|A suit of clothes: reduced initial het vowel.
1494|0|לִשְׁתּוֹת|To drink: missing shin dot.
1495|0|מָחָר|Tomorrow: initial qamats rather than patah.
1497|0|מִתּוֹכָהּ|Out of it: missing tav dagesh after min prefix.
1499|0|הִתְפַּלֵּא|He wondered: final lamed tsere, not patah.
1500|0|הִתְפַּלֵּא|He wondered: transposed/misplaced verb vowels and dagesh.
1501|0|וְהִנִּיחַ|And laid foundations: missing furtive patah.
1502|0|וְהִנִּיחַ|And lay down: initial hiriq and missing nun dagesh.
1503|0|וְשֶׁלֹּא|And that not: relative shin segol, not patah.
1506|0 1|וְשָׁתוּ|And they drank: missing shin dot.
1508|0 1|יָפְיָהּ|Her beauty: missing mappiq.
1509|0|לְאֹשֶׁר|לאשר ולשמחה: to happiness, not relative אשר; missing holam.
1514|0|צִוְּתָה|She ordered: missing vav dagesh.
1518|0|לְגַמְרֵי|Completely: final resh tsere, not hiriq.
1522|0|מִסָּבִיב|Around the place: samekh qamats, not sheva.
1523|0|מִסָּבִיב|Around: missing samekh dagesh.
1526|0|אֱלוֹהַּ|Deity: furtive patah, not qamats, under final he with mappiq.
1527|0 1|אֲמַלֵּא|I shall fulfill: reduced initial aleph hataf patah.
1529|0|הָאֱמוּנָה|The faith: wrong aleph hataf vowel.
1530|0|הַמֻּסְלִמִים|The Muslims: article patah, not sheva.
1531|0|הַמֻּסְלִמִים|The Muslims: lamed hiriq, not sheva.
1532|0|הַשְּׂמָאלִית|The left eye: wrong sin vowel and extraneous mem dagesh.
1533|0|הַשִּׁשִּׁי|The sixth day: missing second shin dagesh.
1535|0|וּכְשֶׁהָיָה|And when he needed: missing shuruq; kaf rafe after it.
1538|0|לְהַשִּׂיג|To obtain: sin, not shin.
1541|0|נִשְׁאֲרָה|Only one hour remains: reduced aleph vowel in ordinary running prose.
1542|0|נִשְׁאֲרָה|One request remains: missing shin dot.
1545|0 1|שֶׁקּוֹרִין|Which they call: missing qof dagesh after relative prefix.
1548|0|הָאֲסוּרִים|Prison: remove redundant hiriq on shuruq carrier.
1550|0|הַמִּדּוֹת|The qualities: multiple displaced vowels/dagesh.
1551|0|הָרָעָה|That misfortune: article/resh/ayin qamats, no final he vowel.
1552|0|וְחָזְרָה|And she returned: misplaced/missing vowels.
1559|0|כְּשֶׁהֵאִיר|When morning dawned: relative prefix missing dot and wrong vowel.
1562|0|מֵאוֹתוֹ|From that dust: min prefix tsere before aleph.
1564|0|מַגִּיעַ|The illness reaches them: missing furtive patah.
1565|0|סִימָן|Sign of a beard: missing/misplaced mem qamats.
1567|0|עוֹשִׂים|They do this: holam, not shuruq.
1572|0|הַמַּשְׁקֶה|The drink: extraneous qof dagesh.
1573|0|הַשֵּׁדִים|The demons: missing shin dot.
1574|0|הַשֻּׁלְחָן|The table: missing shin dot.
1576|0|וְצִוָּהוּ|And ordered him: vav qamats, not patah.
1579|0|לְמַלֵּא|To fulfill your request: mem patah and lamed dagesh.
1583|0|רָאֲתָה|She saw money: reduced aleph vowel in running prose.
1585|0|שֶׁזֶּהוּ|That this is: missing zayin dagesh.
1594|0|יַגִּיעַ|Will reach: missing furtive patah.
1595|0|יִצְחָק|Patriarch Isaac: initial hiriq, not tsere.
1596|0|כּוּשִׁי|A Cushite man: shuruq, not holam.
1599|0|לְבַדּוֹ|Alone: missing dalet dagesh.
1601|0|לוֹקֵחַ|You take: missing furtive patah.
1605|0|נָפְלָה|The blow fell: pe sheva in running prose.
1606|0|נִשְׁאֲרוּ|Scars remained: reduced aleph vowel in running prose.
1607|0|נִשּׂוּאִין|Marriage: missing aleph hiriq.
1608|0|עָנִינוּ|ולא ענינו לה כלום: we answered her nothing, not his matter; final mark should be shuruq.
1611|0 1|אֶרְאֶה|I shall show you: initial aleph segol, not patah.
1618|0|לְהָשִׁיב|To reply: missing shin dot.
1619|0 1|מַהוּ|What it is: missing shuruq.
'''
for line in DATA_DECISIONS.strip().splitlines():
    if not line.strip():
        continue
    group, occurrence_numbers, after, reason = line.split('|')
    add(int(group), [int(i) for i in occurrence_numbers.split()], after, reason)

if __name__ == '__main__':
    out = ROOT / 'models/corpus-full'
    payload = build_proposals(DECISIONS, out / 'extra-variants-proposals.json')
    # These selected groups had ALL displayed occurrences read but received no
    # correction (valid reading, uncertainty, or an unrecoverable base defect).
    retained_context_groups = {
        8,13,24,33,35,41,55,70,89,109,116,127,165,173,182,216,235,
        240,251,252,265,272,276,277,289,
        630,631,638,653,663,666,698,718,726,727,741,780,807,817,831,
        844,853,888,896,907,912,945,958,961,
        988,996,997,998,999,1001,1009,1059,1064,1071,1083,1085,1100,
        1108,1109,1120,1133,1149,1152,1159,1169,1175,1177,1179,1192,
        1194,1195,1197,1201,1217,1231,1256,1259,1269,1294,1299,1301,
        1302,1313,1316,1328,1346,1347,1367,1376,1377,1388,1393,1397,
        1399,1427,1432,1434,1437,1446,1451,1456,1476,1489,1491,1510,
        1511,1517,1557,1566,1569,1575,1581,1584,1592,1602,1604,1615,1617,
    }
    CONTEXT_GROUPS.update(f'variant-{i:05d}' for i in retained_context_groups)
    explicit_retains = {
        630: 'Proper name component after d’ in Dhat al-Dawahi, not object marker.',
        631: 'Proper name component after d’ in Dhat al-Dawahi.',
        632: 'Occurrence 0002 is a quoted grammatical syllable in a vocalization explanation; preserve literally.',
        653: 'Chapter/section number לא, not lexical negation.',
        663: 'Vocalized prefix before divine-name abbreviation, not feminine pronoun.',
        666: 'Divine-name abbreviation in a scriptural quotation, preserve source convention.',
        698: 'First-person future disobey אמרה, not she said.',
        718: 'Arabic honorific Umm, part of a name, not conditional if.',
        726: 'Imperative be in a traditional vocalization.',
        727: 'Imperative be; preserve older-register vowel variation.',
        741: 'Initial conjunctive dagesh after מה; no whole-word normalization approved.',
        780: 'Unpointed permutation of divine-name letters, not plural were.',
        807: 'Possible conjunctive dagesh after ומה; preserve.',
        817: 'Poetic pausal vowel; do not normalize without primary edition.',
        831: 'Quoted Biblical verb reigned with pausal vowel, not noun king.',
        844: 'Poetry requires a primary edition to settle possible lanu/lan-nu reading.',
        853: 'His saying, not they said.',
        888: 'My jug, not in order to.',
        896: 'Conjunctive dagesh after מה; preserve.',
        907: 'We shall marry you to a woman, a verb, not president.',
        912: 'Permutation of divine-name letters, not interjection.',
        945: 'Divine elders: adjective אלהיים written defectively, not noun God.',
        958: 'Feminine imperative drink, not numeral two.',
        961: 'I set my heart: archaic past of שית, not numeral two.',
        988: 'Mountains of Isfahan, not discourse particle והרי.',
        996: 'Historical Arabic title transcription; preserve shin/sin variation pending edition evidence.',
        997: 'Abbreviation etc. retained as source typography.',
        998: 'Abbreviation etc. retained as source typography.',
        999: 'Abbreviation etc. retained as source typography.',
        1001: 'מִבַּקֵּשׁ after חדל/פסק is min plus infinitive seeking, not participle.',
        1009: 'Verse number מא, not lexical word.',
        1059: 'Source defect: לבו appears intended לבוא in יזדמן לי לבו בחברתם; cannot repair with marks only.',
        1064: 'Pausal Biblical divine-name בעל in quoted/scriptural register.',
        1071: 'Duplicate structural final-nun holam is already proposed by structural manifest.',
        1083: 'Older qal נגש variation not sufficiently disproven.',
        1085: 'Fire offering אשה, not woman.',
        1100: 'Source defect: מסובב חכם וכוסס כאילו הוא אוכל has a damaged word; marks alone cannot recover missing/incorrect base letters.',
        1108: 'Feminine you died מַתְּ, not masculine dead.',
        1109: 'Letter-by-letter acronym exposition, not ordinary unmarked word.',
        1120: 'The abundant cargo: feminine רבה, not adverb הרבה.',
        1133: 'Your night לילך, not infinitive to go.',
        1149: 'Delicate adjective עדין, not still.',
        1152: 'Its pleasantness, with possible conjunctive dagesh after מה; not a personal name.',
        1159: 'She loved, not noun love.',
        1169: 'Pausal עתה at end of clause.',
        1175: 'Instruction noun לקח in coordinated pair with מדע; not verb took.',
        1177: 'The matter reached him: masculine object suffix, not they arrived.',
        1179: 'Poor in substance דלת החמר, not door.',
        1192: 'Conjunctive dagesh after מה.',
        1194: 'Name Hijaz split by apostrophe, not unpointed אז.',
        1195: 'Arabic personal name Alam al-Din, not young man.',
        1197: 'Old age affects the body, not an old man.',
        1201: 'Compared with another, not causal מאחר.',
        1217: 'Aramaic expression; avoid changing doubtful historic dagesh placement.',
        1231: 'Historic full/reduced נערות vocalization; retain without edition proof.',
        1256: 'A leaf, not she ascended.',
        1259: 'Philosophical discussion of eyesight; noun ראות may differ from infinitive לראות.',
        1269: 'Older-register כמה שנאמר meaning as said; do not substitute modern כמה meaning how many.',
        1294: 'Approximation noun קרוב, not adjective near.',
        1299: 'A full thigh, not marketplace.',
        1301: 'From writing, min plus כתב, not noun letter.',
        1302: 'Construct letter of; patah is not disproven.',
        1313: 'Vowel before a following hyphen/maqaf in older Hebrew needs edition verification.',
        1316: 'From the request of the nations: min plus construct noun בקשת, not feminine participle.',
        1328: 'Historic foreign philosophical term pronunciation/holam placement; not safely normalized.',
        1346: 'Aramaic-derived לקבל meaning opposite, not to receive.',
        1347: 'Aramaic-derived לקבל meaning opposite; vowel tradition uncertain.',
        1367: 'The oud musical instrument, not conjunction בעוד.',
        1376: 'Article before historical חָכְמוֹת vowel spelling needs an edition, not majority rule.',
        1377: 'Poetic pausal verb הלכו.',
        1388: 'From the hand of, not immediately.',
        1393: 'Substance noun ממש in medieval philosophy, not modern adverb ממש.',
        1397: 'Logical verification noun אמות, not nations.',
        1399: 'The spoken word, adjectival דבור, not noun speech.',
        1427: 'Canopy כילה in defective spelling, not bride.',
        1432: 'Pausal mountain at sentence end.',
        1434: 'Passive verb referring to unsullied purity; not Sabbath; older hophal vowel left intact.',
        1437: 'Personal name Muhammad: no name vocalization correction approved without source.',
        1446: 'Doubtful historical prefix dagesh; retained conservatively.',
        1451: 'Psalm number קלז split by quotation mark, not adjective light.',
        1456: 'In the path, not preposition for.',
        1476: 'I was given into your hands: passive verb, not I gave.',
        1489: 'Biblical quotation ילך נא: retain quoted vocalization.',
        1491: 'Poetic/older verb vowel; primary edition required.',
        1510: 'Older relative-prefix contraction, not safely normalizable.',
        1511: 'From Khan Masrur: proper-place construct, not from here.',
        1517: 'Missing source letter before היות is already recorded as structural source defect.',
        1557: 'Biblical מה ילד יום: verb will bring forth, not child.',
        1566: 'Construct sign of anger, not absolute noun.',
        1569: 'Construct dust of Ja’far, not absolute noun.',
        1575: 'Older Hebrew definite construct two householders; not the second.',
        1581: 'Conjunctive dagesh after מה.',
        1584: 'Poetic pausal ראתה.',
        1592: 'At the time of her parting, infinitive suffix, not the mule.',
        1602: 'Reddened meat, not from a person.',
        1604: 'Poetic pausal נסעו.',
        1615: 'Poetic pausal ירדה in both rhyming passages.',
        1617: 'To make wind blow, potentially נשב causative; not reply. Retain pending primary edition.',
    }
    NOTES.update({f'variant-{i:05d}': note for i, note in explicit_retains.items()})
    proposals = {p['id'] for p in payload['patches']}
    domains = {'biblical','garbage','law','lyrics','poetry','religious'}
    coverage = []
    for row in groups():
        if row['domain'] not in domains:
            continue
        read_ids = [o['id'] for o in row['occurrences'] if row['id'] in CONTEXT_GROUPS or
                    (row['domain'] == 'biblical' and o['path'] != 'biblical/bible.txt')]
        proposed = [o['id'] for o in row['occurrences'] if o['id'] in proposals]
        header_only = [o['id'] for o in row['occurrences'] if o['id'] not in read_ids]
        coverage.append({
            'id':row['id'], 'domain':row['domain'], 'form':row['form'],
            'occurrences':len(row['occurrences']), 'header_screened':True,
            'context_read_ids':read_ids, 'proposed_ids':proposed,
            'context_read_retained_ids':[i for i in read_ids if i not in proposals],
            'header_only_ids':header_only,
            'disposition': ('contextual_proposals' if proposed else
                            'context_read_retained' if read_ids else 'header_screened_retained_or_unresolved'),
            'reason': NOTES.get(row['id'],
                'No change approved beyond the enumerated proposals. Header-only screening recognizes plausible inflections, homonyms, source typography, pausal/Aramaic/Biblical forms and unresolved variants; it does not certify every occurrence as correct.'),
        })
    report = {'schema_version':1, 'corpus_revision':'28b8d99',
              'scope':'All 1675 assigned variant headers screened. Contextual reading is explicitly enumerated; proposed occurrences all context-read. No corpus text written.',
              'hash_contract':'Proposal SHA-256 and offsets bind to original raw UTF-8 working-file bytes with CRLF; no Unicode or newline normalization.',
              'counts':{'groups':len(coverage), 'occurrences':sum(r['occurrences'] for r in coverage),
                        'context_read_occurrences':sum(len(r['context_read_ids']) for r in coverage),
                        'header_only_occurrences':sum(len(r['header_only_ids']) for r in coverage),
                        'proposals':len(proposals)}, 'groups':coverage}
    (out/'extra-variants-coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    queue = [{'id':r['id'],'form':r['form'],'domain':r['domain'],
              'remaining_context_ids':r['header_only_ids'],'reason':r['reason']}
             for r in coverage if r['header_only_ids']]
    (out/'extra-variants-context-queue.json').write_text(json.dumps(queue,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    assert all(p in {i for r in coverage for i in r['context_read_ids']} for p in proposals)
    print(json.dumps(report['counts']))
