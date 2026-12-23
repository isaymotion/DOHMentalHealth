import sys, asyncio
from playwright.async_api import async_playwright
base = sys.argv[1]; w,h = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv)>3 else (1440,900)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width':w,'height':h}, service_workers='block')
        pg = await ctx.new_page(); errs=[]
        pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.on('pageerror', lambda e: errs.append('PAGEERR '+str(e)))
        await pg.goto(base); await pg.wait_for_timeout(400)
        pages = await pg.evaluate("[...document.querySelectorAll('.nav-item[data-page]')].map(b=>b.dataset.page)")
        for name in pages:
            n=len(errs)
            await pg.evaluate("p=>document.querySelector('.nav-item[data-page=\"'+p+'\"]').click()", name)
            await pg.wait_for_timeout(150)
            info = await pg.evaluate("""()=>({h1:(document.querySelector('#main h1')||{}).textContent, len:document.getElementById('main').innerText.length, ov:document.documentElement.scrollWidth-innerWidth, btns:document.querySelectorAll('#main button').length, und:(document.getElementById('main').innerText.match(/undefined|NaN|\\[object Object\\]|null\\b/g)||[]).slice(0,5)})""")
            # click every button in main once (non-destructive ones) to surface handler errors
            labels = await pg.evaluate("[...document.querySelectorAll('#main button')].map(b=>b.textContent.trim().slice(0,40))")
            print(name, '|', info, '| new errors:', errs[n:])
        # deep-interaction: for each page click each main button by index, re-render page between
        skip = ('reset','delete','clear','import','print','export','download','remove','erase')
        pg.on('dialog', lambda d: asyncio.ensure_future(d.dismiss()))
        for name in pages:
            await pg.evaluate("p=>document.querySelector('.nav-item[data-page=\"'+p+'\"]').click()", name)
            await pg.wait_for_timeout(80)
            count = await pg.evaluate("document.querySelectorAll('#main button').length")
            for i in range(min(count,60)):
                await pg.evaluate("p=>document.querySelector('.nav-item[data-page=\"'+p+'\"]').click()", name)
                lab = await pg.evaluate("i=>{const b=document.querySelectorAll('#main button')[i];return b?b.textContent.trim().slice(0,50):null}", i)
                if not lab or any(s in lab.lower() for s in skip): continue
                n=len(errs)
                await pg.evaluate("i=>document.querySelectorAll('#main button')[i].click()", i)
                await pg.wait_for_timeout(40)
                bad = await pg.evaluate("(document.getElementById('main').innerText.match(/undefined|NaN|\\[object Object\\]/g)||[]).slice(0,3)")
                empty = await pg.evaluate("document.getElementById('main').innerText.trim().length<20")
                if errs[n:] or bad or empty: print('  BTN', name, repr(lab), errs[n:], bad, 'EMPTY' if empty else '')
                try:
                    await pg.evaluate("document.querySelector('dialog[open]')?.close()")
                except Exception: pass
        await b.close()
asyncio.run(main())
