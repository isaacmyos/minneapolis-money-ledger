import asyncio,sys,json
from playwright.async_api import async_playwright
ROUTES=['','proposals','timeline','revenue','spending','departments','dept/Police','dept/Neighborhood%20Safety','dept/Information%20Technology','taxes','capital','about','nope']
BASE='http://localhost:8765/index.html#/'
async def main():
    only=sys.argv[1:] 
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        problems=[]
        for w,h in [(1280,900),(390,844)]:
            for theme in ['light','dark']:
                ctx=await b.new_context(viewport={'width':w,'height':h},color_scheme=theme,device_scale_factor=1)
                pg=await ctx.new_page()
                errs=[]
                pg.on('console',lambda m: errs.append(m.text) if m.type in('error','warning') else None)
                pg.on('pageerror',lambda e: errs.append('PAGEERROR '+str(e)))
                await pg.goto(BASE,wait_until='networkidle')
                for r in ROUTES:
                    if only and r not in only: continue
                    errs.clear()
                    await pg.evaluate('h=>location.hash=h','#/'+r)
                    await pg.wait_for_timeout(1400)
                    ov=await pg.evaluate('()=>[document.documentElement.scrollWidth,innerWidth,[...document.querySelectorAll("main *")].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&!e.closest(".scroll")&&getComputedStyle(e).position!=="fixed"}).slice(0,5).map(e=>e.tagName+"."+e.className+":"+Math.round(e.getBoundingClientRect().right))]')
                    name=(r or 'home').replace('/','_').replace('%20','-')
                    await pg.screenshot(path=f'/home/claude/mpls-budget/test/shots/{name}_{w}_{theme}.png',full_page=True)
                    if errs or ov[0]>ov[1] or ov[2]:
                        problems.append((r,w,theme,errs[:3],ov))
                await ctx.close()
        await b.close()
        print(json.dumps(problems,indent=1) if problems else 'NO PROBLEMS')
asyncio.run(main())
