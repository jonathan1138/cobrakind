"""Search filter sheets: a Select all / Unselect all row on top picks or drops every value listed (the find field narrows it).
   Also: A to Z series lists open fully on desktop the first time; the desktop Explore strip fits its cards.
   python3 tools/check/facet_selectall.py"""
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,True,'')
    pg.goto(BASE+'#search');pg.wait_for_timeout(2500)
    ks=pg.evaluate("[...document.querySelectorAll('[data-srf]')].map(b=>b.dataset.srf)");print('facets',ks)
    k='funko' if 'funko' in ks else ks[0]
    pg.locator(f'[data-srf="{k}"]').first.click();pg.wait_for_timeout(800)
    S="(()=>{const a=document.querySelector('[data-selall]');return [a&&a.innerText.replace(/\\s+/g,' '),a&&a.getAttribute('aria-pressed'),document.querySelectorAll('#intm [data-v].on').length,document.querySelectorAll('#intm [data-v]').length,document.querySelector('#intm [data-go]').innerText]})()"
    print('start',pg.evaluate(S));pg.locator('[data-selall]').click();pg.wait_for_timeout(300);print('after select all',pg.evaluate(S))
    pg.locator('#intm [data-v]').first.click();pg.wait_for_timeout(200);print('one dropped (mixed)',pg.evaluate(S))
    pg.locator('[data-selall]').click();pg.wait_for_timeout(300);print('select all again',pg.evaluate(S))
    pg.locator('[data-selall]').click();pg.wait_for_timeout(300);print('unselect all',pg.evaluate(S))
    pg.screenshot(path='/tmp/ks/facet.png')
    if pg.locator('#srfq').count():
        pg.fill('#srfq','ac');pg.wait_for_timeout(400);print('narrowed',pg.evaluate(S));pg.locator('[data-selall]').click();pg.wait_for_timeout(300);print('select shown',pg.evaluate(S))
    pg.locator('#intm [data-go]').click();pg.wait_for_timeout(1200);print('summary',pg.evaluate("(document.querySelector('.srsum,#srsum')||{}).innerText||''")[:80])
    pg.set_viewport_size({'width':1280,'height':900});go(pg,'#arseries',2500)
    print('series letters open on desktop',pg.evaluate("[document.querySelectorAll('details.slsec').length,document.querySelectorAll('details.slsec[open]').length,document.querySelector('#asqall').innerText]"))
    print('explore cards fit',pg.evaluate("(()=>{const n=document.querySelector('.brgrp>.brquick');return [n.scrollWidth<=n.clientWidth+1,[...n.children].every(a=>a.getBoundingClientRect().left>=n.getBoundingClientRect().left-1)]})()"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
