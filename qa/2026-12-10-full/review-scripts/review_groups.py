import json,sys,unicodedata
from pathlib import Path
from collections import defaultdict

path=Path(__file__).parent/sys.argv[1]
data=json.loads(path.read_text(encoding='utf8'))
if isinstance(data,list): data={'patches':data}
if 'patches' not in data: data['patches']=data['proposals']
groups=defaultdict(list)
for row in data['patches']:
    groups[row['before'],row['after'],row['reason']].append(row)
start=int(sys.argv[2]) if len(sys.argv)>2 else 0
count=int(sys.argv[3]) if len(sys.argv)>3 else 100
for i,((before,after,reason),rows) in enumerate(list(groups.items())[start:start+count],start):
    print(i,rows[0]['id'],before,'=>',after,'n='+str(len(rows)),reason)
    if '--contexts' in sys.argv:
        for row in rows:
            ctx=''.join(c for c in row['context'] if not unicodedata.category(c).startswith('M'))
            print(' ',row['id'],ctx.replace('\r','').replace('\n',' '))
print('TOTAL',len(groups),'groups',len(data['patches']),'patches')
