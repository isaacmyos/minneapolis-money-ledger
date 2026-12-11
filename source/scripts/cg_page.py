import asyncio,json,sys,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1400,'height':1000})
        api={}
        async def onresp(r):
            if 'gw.cleargov.com' in r.url and r.request.method in('GET','POST'):
                try: api[r.request.method+' '+r.url+' '+(r.request.post_data or '')[:300]]=await r.text()
                except: pass
        pg.on('response',onresp)
        await pg.goto(sys.argv[1],wait_until='networkidle',timeout=90000)
        await pg.wait_for_timeout(6000)
        for k,v in api.items(): print(k[:400],len(v))
        json.dump(api,open(sys.argv[2],'w'))
        t=await pg.inner_text('body')
        open(sys.argv[2]+'.txt','w').write(t)
        await b.close()
asyncio.run(main())
