import asyncio,sys
from playwright.async_api import async_playwright
B=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block'); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        H=lambda: pg.evaluate("location.hash+' | '+(document.querySelector('#main h1')||{}).textContent")
        await pg.goto(B); await pg.wait_for_timeout(300)
        st=lambda: pg.evaluate("[backButton.disabled,forwardButton.disabled]")
        print('start',await H(),await st())
        # drawer via More
        await pg.click('#tabMenu'); await pg.wait_for_timeout(350)
        print('drawer open',await pg.evaluate("document.body.classList.contains('drawer-open')&&getComputedStyle(sidenav).visibility"))
        await pg.screenshot(path='shots/phone-drawer.png')
        await pg.click('.nav-item[data-page="reviewqueue"]'); await pg.wait_for_timeout(200)
        print('rq',await H(),await st(), 'drawer', await pg.evaluate("document.body.classList.contains('drawer-open')"))
        await pg.click('.tabbar [data-tab="cases"]'); await pg.wait_for_timeout(150)
        # start a formerly broken case
        await pg.evaluate("[...document.querySelectorAll('[data-case]')].find(b=>b.dataset.case==='rights-concern').click()"); await pg.wait_for_timeout(200)
        print('case',await H())
        await pg.evaluate("document.querySelector('[data-action=begin]').click()"); await pg.wait_for_timeout(100)
        print('case step2 tag',await pg.evaluate("document.querySelector('#main .tag').textContent"))
        await pg.mouse.click(78,28); await pg.wait_for_timeout(150)   # back = step back in case
        print('back in case',await H(),await pg.evaluate("document.querySelector('#main .tag').textContent"))
        await pg.mouse.click(78,28); await pg.wait_for_timeout(250); print('back1',await H(),await st())
        await pg.mouse.click(78,28); await pg.wait_for_timeout(250); print('back2',await H(),await st())
        await pg.mouse.click(122,28); await pg.wait_for_timeout(250); print('fwd',await H(),await st())
        await pg.reload(); await pg.wait_for_timeout(300); print('reload',await H(),await st())
        await pg.goto(B+'#/studyguide/mental-health-irr'); await pg.wait_for_timeout(300); print('deep',await H(), await pg.evaluate("document.querySelector('.jump__t')?.textContent"))
        await pg.goto(B+'#/nonsense'); await pg.reload(); await pg.wait_for_timeout(300); print('bad route',await H())
        # search overlay
        await pg.click('#searchToggle'); await pg.keyboard.type('suicide'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='shots/phone-search.png')
        print('search hits',await pg.evaluate("document.querySelectorAll('[data-search-hit]').length"))
        await pg.evaluate("document.querySelector('[data-search-hit]').click()"); await pg.wait_for_timeout(200); print('after hit',await H(), await pg.evaluate("document.body.classList.contains('search-open')"))
        # Aa sheet
        await pg.click('#themeToggle'); await pg.wait_for_timeout(150); await pg.screenshot(path='shots/phone-aa.png')
        print('modes',await pg.evaluate("[...document.querySelectorAll('input[name=dsTheme]')].map(i=>i.value+(i.checked?'*':''))"))
        await pg.evaluate("document.querySelector('input[name=dsTheme][value=dark]').click()"); print('theme',await pg.evaluate("[document.documentElement.dataset.theme,localStorage.getItem('mindplan-theme'),document.getElementById('theme-color').content]"))
        await pg.evaluate("document.querySelector('input[name=dsTheme][value=auto]').click()"); print('auto',await pg.evaluate("[document.documentElement.dataset.theme||null,localStorage.getItem('mindplan-theme')]"))
        await pg.evaluate("document.querySelector('.ds__done').click()")
        # exam shuffle + scoring: answer every practice question correctly by original index
        await pg.goto(B+'#/assessment'); await pg.wait_for_timeout(200)
        await pg.evaluate("[...document.querySelectorAll('#main button')].find(b=>/Start practice/.test(b.textContent)).click()")
        pos=[]
        for i in range(40):
            info=await pg.evaluate("""()=>{const bs=[...document.querySelectorAll('[data-assess-answer]')];if(!bs.length)return null;const q=window.MINDPLAN_ASSESSMENT.questions.find(q=>document.querySelector('.assessment-question h2').textContent===q.prompt);const i=bs.findIndex(b=>Number(b.dataset.assessAnswer)===q.correct);const letters=bs.map(b=>b.textContent.trim()[0]).join('');bs[i].click();return [i,q.type,letters]}""")
            if info is None: break
            pos.append(info)
            fb=await pg.evaluate("document.querySelector('.feedback h3')?.textContent")
            assert fb=='Correct',fb
            nxt=await pg.evaluate("(document.querySelector('[data-assess-next]')||document.querySelector('[data-assess-finish]')).dataset.assessFinish!==undefined")
            await pg.evaluate("(document.querySelector('[data-assess-next]')||document.querySelector('[data-assess-finish]')).click()")
            if nxt: break
        print('correct positions',[p[0] for p in pos if p[1]=='single'],'letters',set(p[2] for p in pos))
        print('result',await pg.evaluate("document.querySelector('.score-summary h2')?.textContent"))
        # multi in release14 bank: letters vs correct selections
        await pg.goto(B+'#/home'); await pg.goto(B+'#/assessment'); await pg.reload(); await pg.wait_for_timeout(200)
        print('errors',errs)
        await b.close()
asyncio.run(main())
