import asyncio,json,sys,os,re
from playwright.async_api import async_playwright
DOC=sys.argv[1]; OUT=sys.argv[2]; ids=json.load(open(sys.argv[3]))
os.makedirs(OUT,exist_ok=True)
async def one(ctx,pid,name):
    fn=os.path.join(OUT,pid+'.txt')
    if os.path.exists(fn) and os.path.getsize(fn)>200: return
    pg=await ctx.new_page()
    api={}
    async def onresp(r):
        if 'block-data' in r.url:
            try: api[r.url]=await r.json()
            except: pass
    pg.on('response',onresp)
    try:
        await pg.goto('https://city-minneapolis-mn-cleardoc.cleargov.com/%s/%s/d'%(DOC,pid),wait_until='networkidle',timeout=120000)
        await pg.wait_for_timeout(9000)
        t=await pg.inner_text('main') if await pg.query_selector('main') else await pg.inner_text('body')
        i=t.find('Back to navigation')
        if i>=0: t=t[i+18:]
        open(fn,'w').write(name+'\n'+t)
        json.dump(api,open(os.path.join(OUT,pid+'.data.json'),'w'))
        print('ok',pid,name,len(t),flush=True)
    except Exception as e: print('ERR',pid,e,flush=True)
    await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000})
        sem=asyncio.Semaphore(3)
        async def run(i):
            async with sem: await one(ctx,i[0],i[1])
        await asyncio.gather(*[run(i) for i in ids])
        await b.close()
asyncio.run(main())
