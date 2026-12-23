import sys, asyncio, json
from playwright.async_api import async_playwright
base, out, routes = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
sizes = {'phone':(390,844),'tablet':(820,1180),'desk':(1440,900)}
want = sys.argv[4].split(',') if len(sys.argv)>4 else list(sizes)
scheme = sys.argv[5] if len(sys.argv)>5 else 'light'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for s in want:
            w,h = sizes[s]
            ctx = await b.new_context(viewport={'width':w,'height':h}, color_scheme=scheme, service_workers='block')
            pg = await ctx.new_page()
            errs=[]
            pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
            pg.on('pageerror', lambda e: errs.append('PAGEERR '+str(e)))
            for r in routes:
                await pg.goto(base + ('#'+r if r else ''))
                await pg.wait_for_timeout(500)
                await pg.screenshot(path=f'{out}/{s}-{scheme}-{(r.strip("/").replace("/","_")) or "home"}.png')
                ov = await pg.evaluate('document.documentElement.scrollWidth - innerWidth')
                if ov>0: print(s, r, 'H-OVERFLOW', ov)
            if errs: print(s, 'ERRORS', errs[:8])
            await ctx.close()
        await b.close()
asyncio.run(main())
