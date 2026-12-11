import json,re,html,os,sys,glob
idx={i[0]:i for i in json.load(open('/home/claude/mpls-budget/research/raw/cg/index.json'))}
def h2t(s):
    s=re.sub(r'(?i)</t[dh]>','\t',s)
    s=re.sub(r'(?i)</tr>|<br\s*/?>|</p>|</li>|</h\d>','\n',s)
    s=re.sub(r'(?is)<img[^>]*src="([^"]+)"[^>]*>',r'[IMG \1]',s)
    s=re.sub('<[^>]+>','',s); s=html.unescape(s).replace('\xa0',' ')
    s=re.sub(r'[ ]+',' ',s); s=re.sub(r'\n\s*\n+','\n',s)
    return s.strip()
types=set()
def walk(x,out):
    if isinstance(x,dict):
        t=x.get('type')
        if t: types.add(t)
        c=x.get('content')
        if isinstance(c,dict):
            for k in ('headline','documentData','title','text'):
                if isinstance(c.get(k),str): out.append(h2t(c[k]))
            if c.get('imageUrl'): out.append('[IMG '+c['imageUrl']+']')
            if t not in ('TEXT','HEADLINE','IMAGE','COVER_TITLE'):
                out.append('[%s content keys: %s]'%(t,list(c.keys())[:15]))
        for k,v in x.items():
            if k!='content': walk(v,out)
    elif isinstance(x,list):
        for i in x: walk(i,out)
for fn in glob.glob('/home/claude/mpls-budget/research/raw/cg/*.json'):
    pid=os.path.basename(fn)[:-5]
    if pid=='index':continue
    try: d=json.load(open(fn))
    except Exception as e: print('bad',fn);continue
    out=[]
    walk(d,out)
    name=idx.get(pid,[pid,'?'])[1]
    open('/home/claude/mpls-budget/research/raw/cgtxt/%s_%s.txt'%(pid,re.sub(r'\W+','_',name)[:50]),'w').write(name+'\n'+'\n'.join(out))
print(types)
