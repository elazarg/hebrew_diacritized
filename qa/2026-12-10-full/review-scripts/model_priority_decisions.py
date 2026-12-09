"""Context-read additions from model-only priority queue; model output is not gold."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research/corpus_quality'))
from full_pass_review import legacy
OUT=Path(__file__).parent
source=OUT/'model-only-systematic-priority.jsonl'
rows=[json.loads(line) for line in source.read_text(encoding='utf8').splitlines()]
decisions=[([2,3],'מְנַסֶּה','Trying to register/retrieve a receipt; missing samekh dagesh.'),
([4,5],'לְטִיּוּל','Going for a trip; missing yod dagesh, retain full spelling.'),
([6,7],'מְהֻסֶּסֶת','Hesitant hand/foot; restore missing samekh dagesh while retaining the valid passive-adjective qubuts.'),
([8,13],'בְּבַקָּשָׁה','Polite please, missing qof dagesh.'),
([9,10],'הַצִּיפּוֹרִים','The birds; missing article patah and tsadi dagesh.'),
([11,12],'הַתַּפְקִיד','The role; missing tav dagesh after definite article.'),
([14,15],'הַתְּמוּנוֹת','The pictures; missing tav dagesh after definite article.'),
([16,25],'עוֹתָקִים','Copies of a field / newspaper copies; holam on written vav, not ayin hataf qamats.'),
([21,22],'לְנַהָג','Became a taxi driver; nahag with he qamats and no final gimel dagesh.'),
([23,24],'הַמַּדָּע','The science world / museum; missing dalet dagesh.')]
patches=[]
for indexes,after,reason in decisions:
    for index in indexes:
        row=rows[index]; raw=(ROOT/'hebrew_diacritized'/row['path']).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==row['source_sha256']
        assert raw.decode('utf8')[row['offset']:row['end']]==row['before']
        patches.append({k:row[k] for k in ['path','role','offset','end','before','context']}|{
            'id':f'model-priority-{index:03d}','sha256':row['source_sha256'],
            'after':legacy(after),'reason':reason})
report={'schema_version':1,'patches':patches,'queue_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
    'coverage':{'context_read':len(rows),'proposed':len(patches),
        'retained':[{'indexes':[0,1],'reason':'Biblical ligmalleikha has valid lamed dagesh; reject model.'},
        {'indexes':[17,18],'reason':'Foreign-name Hubble vowel convention uncertain; retain.'},
        {'indexes':[19,20],'reason':'Lamed dagesh after mah can be conjunctive dehiq; retain.'}]}}
(OUT/'model-priority-proposals.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(len(patches))
