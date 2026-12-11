import asyncio,json,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page()
        reqs=[]
        pg.on('response',lambda r: reqs.append((r.status,r.url,r.headers.get('content-type',''))))
        await pg.goto(sys.argv[1],wait_until='networkidle',timeout=90000)
        await pg.wait_for_timeout(5000)
        for r in reqs:
            if 'font' in r[2] or r[1].endswith(('.woff2','.png','.svg','.css')): continue
            print(r)
        t=await pg.inner_text('body')
        open('/home/claude/mpls-budget/research/raw/cleardoc_render.txt','w').write(t)
        print(t[:3000])
        await b.close()
asyncio.run(main())
