from playwright.sync_api import sync_playwright
import os
U='file://'+os.path.abspath('sets_mock.html')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        for ph in [True,False]:
            ctx=b.new_context(viewport={'width':420,'height':912} if ph else {'width':1280,'height':900},device_scale_factor=2 if ph else 1)
            pg=ctx.new_page();pg.goto(U);
            if light:pg.evaluate("document.body.classList.add('light')")
            pg.wait_for_timeout(400)
            n=f"/tmp/sh/sets_{'phone' if ph else 'desk'}_{'light' if light else 'dark'}.png"
            if ph:
                pg.screenshot(path=n)
            else:
                pg.screenshot(path=n,full_page=False)
            ctx.close()
    b.close()
