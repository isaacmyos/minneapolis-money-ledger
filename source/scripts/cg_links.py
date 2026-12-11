import asyncio,json,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page()
        api=[]
        pg.on('response',lambda r: api.append(r.url) if 'gw.cleargov.com' in r.url else None)
        await pg.goto(sys.argv[1],wait_until='networkidle',timeout=90000)
        await pg.wait_for_timeout(3000)
        # expand TOC: click all toc items
        links=await pg.eval_on_selector_all('a[href]','els=>els.map(e=>[e.getAttribute("href"),e.innerText.trim().slice(0,80)])')
        for l in links:
            if '26434' in (l[0] or '') or l[0].startswith('/'): print(l)
        btns=await pg.eval_on_selector_all('button','els=>els.map(e=>e.innerText.trim().slice(0,60))')
        print(btns[:60])
        print(api)
        await b.close()
asyncio.run(main())
