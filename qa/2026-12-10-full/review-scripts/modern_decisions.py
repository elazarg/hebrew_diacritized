"""Occurrence-specific decisions after reading the displayed full-pass contexts."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "research/corpus_quality"))
from full_pass_review import build_proposals

decisions = []

def approve(group, indexes, after, reason):
    decisions.append({"ids": [f"variant-{group:05d}-{i:04d}" for i in indexes], "after": after, "reason": reason})

approve(2956, [0], "אֲנִי", "First-person pronoun in 'I am listening'; hataf patah and no nun dagesh.")
approve(2963, [0], "אֲבָל", "Adversative conjunction contrasting the Sony console with its competitor, not a mourner.")
approve(2970, [0,1,2], "יֵשׁ", "Existential yesh in each traffic-light question; missing shin dot.")
approve(2975, [0,1], "כָּךְ", "Adverb kakh in the explicit expression ahar kakh, not a patah form.")
approve(2978, [0], "אֶחָד", "One thing that Ron does not understand; masculine numeral requires qamats on het.")
approve(2988, [0], "וְלֹא", "Conjunction plus negation in 'Ron looks and does not understand'; missing holam.")
approve(2992, [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16], "אוֹתָהּ", "Each displayed occurrence is the feminine object/demonstrative otah; missing final mappiq.")
approve(3002, [0], "אַחַת", "One word (feminine numeral); add initial patah and correct het to patah.")
approve(3003, [0,1,2,3,4,5,6,7,8,9,10], "שֶׁלָּהּ", "Each displayed context is feminine singular possession shellah; missing lamed dagesh and final mappiq.")
approve(3008, [0], "הַרְבֵּה", "Many stores in the city, quantity adverb harbeh takes tsere.")
approve(3010, [0], "לָהֶם", "Third-person plural pronominal preposition 'allows them'; qamats on lamed.")
approve(3012, [0], "אֵיךְ", "Question 'how do the drivers know'; Hebrew eikh rather than Yiddish ikh.")
approve(3013, [1], "בָּהּ", "Live in it, referring to the country; missing feminine mappiq. Acronym occurrence excluded.")
approve(3019, [0], "בֶּן", "Adverbial ben-rega, in an instant; not Biblical bin-nun or an Arabic name.")
approve(3021, [0,1,2], "אֵלֶּה", "Plural demonstrative in carriages, refugees, and people colliding; missing lamed dagesh.")
approve(3027, [0,1,2], "שֶׁיֵּשׁ", "Relative she- plus existential yesh; missing yod dagesh.")
approve(3045, [0,2], "בְּמַהֲלַךְ", "During service: construct prepositional bemahalakh, with patah. The absolute noun 'a move' occurrence is excluded.")
approve(3046, [0], "שֶׁהֵם", "Relative clause 'because they receive electricity'; pronoun and conjunction are entirely unmarked.")
approve(3049, [0], "אַבָּא", "Father stops at the traffic light; initial vowel is patah.")
approve(3059, [0], "יוֹנָה", "The established female character Yonah wanted to defend herself, not the future verb yoneh.")
approve(3086, [0,1,2,3], "כּוּלָּם", "Every occurrence quantifies all the people at the traffic light; missing lamed dagesh.")
approve(3089, [0], "מִתּוֹךְ", "Out of 173 countries; missing tav dagesh in mitokh.")
approve(3094, [0], "כְּאִילּוּ", "As if the traffic light does not allow them to pass; missing lamed dagesh.")
approve(3103, [1], "לְיַד", "Next to the traffic light: preposition leyad, not the separate noun hand in 'from hand to hand'.")
approve(3111, [2], "לָכֵן", "Previously, kodem lakhen; adverb has tsere. The two feminine-plural pronominal lakhen occurrences are retained.")
approve(3116, [0], "בְּמִסְגֶּרֶת", "Within the Labor Party framework; missing gimel dagesh.")
approve(3118, [0], "בְּמִסְגֶּרֶת", "Or within another framework, indefinite; remove definite article vowels/dagesh and restore gimel dagesh.")
approve(3127, [0], "בָּעִיר", "In the city already referred to by 'travel to the city'; definite prefix before ayin takes qamats.")
approve(3136, [0], "שֶׁלָּכֶם", "Your house, masculine plural possessive; missing lamed dagesh.")
approve(3155, [0], "לָלֶכֶת", "Infinitive walk in 'when to walk'; initial lamed qamats.")
approve(3165, [0], "נְתַנְיָהוּ", "Bibi Netanyahu, whose family name has patah after tav.")
approve(3181, [0,1], "הֵחֵלּוּ", "The beams began to fall / searches began; missing lamed dagesh in the plural verb.")
approve(3182, [0], "הַמַּצָּב", "The state/mood noun matsav, with qamats on tsadi.")
approve(3183, [0,1,2], "הַמַּצָּב", "The situation/state noun in all three displayed contexts; missing tsadi dagesh.")
approve(3199, [0], "אִישִׁי", "A heavy personal burden on a reservist; adjective ishi, not construct persons.")
approve(3210, [1], "יוֹרְק", "The New York Times; proper name York, not participle spits. Spitting-child occurrence retained.")
approve(3238, [0], "לִפְגּוֹעַ", "Harm child allowances; missing gimel dagesh after consonantal pe with sheva.")
approve(3240, [0], "מְבַקֵּשׁ", "Ron asks his father; missing qof dagesh and shin dot.")
approve(3243, [0,1], "הֵחֵלָּה", "The inventor began asking / baby began crawling; missing lamed dagesh in feminine verb.")
approve(3248, [0], "מִילִּים", "Words in the traffic-light story; missing lamed dagesh while preserving full spelling.")
approve(3261, [1,2], "לְמִי", "To whom: relative pronoun in both fantasy-story contexts, not construct waters in the other occurrence.")
approve(3265, [0], "נִיסָּיוֹן", "Attempt to restrain the defendant; noun nissayon needs qamats on samekh, full yod retained.")
approve(3266, [0], "קַו", "A continuous line stretches through history; ordinary noun kav, patah.")
approve(3284, [0,1], "בְּקַלּוּת", "Easily impressed / easily finished food; missing lamed dagesh in kalut.")
approve(3291, [0], "שֶׁצָּרִיךְ", "A sign that one must stop; relative she- requires tsadi dagesh in tsarikh.")
approve(3296, [0], "לְמַדַּי", "Quite close to the finish; missing dalet dagesh in le-madday.")
approve(3300, [0], "הַצְלָחָה", "Success, not an article attached to a noun tslahah; extraneous tsadi dagesh.")
approve(3301, [0,1], "חַיֵּיהֶם", "Their lives in both inventor-story occurrences; missing consonantal yod dagesh.")
approve(3312, [0], "הַמִּילָּה", "The word 'quietly', not circumcision; missing lamed dagesh, full yod retained.")
approve(3314, [0,1], "לִשְׁתּוֹת", "Drink the lake; missing tav dagesh after consonantal shin sheva.")
approve(3317, [0], "הִזְדַּמְּנוּת", "Opportunity for the son; missing mem dagesh in hitpael-derived noun.")
approve(3322, [0], "לְבַקֵּשׁ", "Ask for her hand; missing qof dagesh in piel infinitive.")
approve(3335, [0], "פְּנִימָה", "Inward in the quoted 'כבוד בת מלך פנימה'; directional he is not a possessive feminine suffix and has no mappiq.")
approve(3336, [0], "קוֹבֵעַ", "The report states: masculine participle kovea needs tsere plus furtive patah.")
approve(3341, [0], "עָצוּם", "Enormous gate: adjective atsum, initial qamats rather than reduced patah.")
approve(3346, [0], "אַגַּב", "Incidentally, electricity workers consume more; missing gimel dagesh.")
approve(3352, [0], "עַכְשָׁו", "Now Ron has a question; restore missing shin dot.")
approve(3353, [0], "עַכְשָׁו", "Now Ron begins to understand; initial patah and missing shin dot.")

if __name__ == "__main__":
    output = ROOT / "models/corpus-full/modern-proposals.json"
    report = build_proposals(decisions, output)
    (output.parent / "modern-decisions.json").write_text(json.dumps(decisions, ensure_ascii=False, indent=2)+'\n', encoding="utf-8")
    print(json.dumps({"patches": len(report["patches"])}))
