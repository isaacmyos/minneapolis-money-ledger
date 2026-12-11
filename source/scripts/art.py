import re,html,sys,json
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
# try JSON-LD articleBody
m=re.findall(r'"articleBody"\s*:\s*"(.*?)(?<!\\)"',s,re.S)
if m and len(max(m,key=len))>800:
    print(json.loads('"'+max(m,key=len)+'"'));sys.exit()
s=re.sub(r'(?is)<(script|style|noscript|nav|footer|header|aside)[^>]*>.*?</\1>','',s)
ps=re.findall(r'(?is)<(p|h2|h3|li)[^>]*>(.*?)</\1>',s)
for t,p in ps:
    x=html.unescape(re.sub('<[^>]+>','',p)).strip()
    if len(x)>25: print(x)
