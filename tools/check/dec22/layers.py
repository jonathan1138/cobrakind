exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import sys,collections
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,False,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#games',3000)
        pg.evaluate("(()=>{const t=[...document.querySelectorAll('#app .mptabs button')].find(b=>/Recent/.test(b.textContent));t&&t.click()})()");pg.wait_for_timeout(3500)
        cdp=ctx.new_cdp_session(pg);got=[]
        cdp.on('LayerTree.layerTreeDidChange',lambda e:got.append(e.get('layers') or []))
        cdp.send('DOM.enable');cdp.send('LayerTree.enable');pg.mouse.wheel(0,100);pg.wait_for_timeout(800)
        L=got[-1] if got else []
        R=collections.Counter()
        for l in L:
            try:
                r=cdp.send('LayerTree.compositingReasons',{'layerId':l['layerId']})['compositingReasonIds']
            except Exception: r=['?']
            for x in r:R[x]+=1
            nm=''
            if l.get('backendNodeId'):
                try:
                    d=cdp.send('DOM.describeNode',{'backendNodeId':l['backendNodeId']})['node'];a=d.get('attributes',[]);nm=d['nodeName']+' '+' '.join(a[i+1] for i in range(0,len(a),2) if a[i] in('class','id'))[:60]
                except Exception:pass
            print('    ',l['width'],'x',l['height'],r,nm)
        print('light' if light else 'dark',len(L),'layers; area MP:',round(sum(l['width']*l['height'] for l in L)/1e6,1))
        for k,v in R.most_common(12):print('  ',v,k)
        ctx.close()
    b.close()
