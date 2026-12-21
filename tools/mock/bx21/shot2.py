import sys;sys.argv=['x','pd'];
src=open('/tmp/bk/bx.py').read()
V=__import__('os').environ.get('V','A')
css=open('/home/claude/cobrakind/tools/mock/bx21/common.css').read()+(open(f'/home/claude/cobrakind/tools/mock/bx21/{V}.css').read() if V!='0' else '')
if V=='0':css=''
src=src.replace("        go(pg,r,2500)\n","        go(pg,r,2500);pg.add_style_tag(content=CSS);pg.wait_for_timeout(300)\n").replace("f'/tmp/ks/bx_{tag}_{r[1:]}.png'","f'/tmp/ks/mk_{V}_{r[1:]}.png'")
CSS=css
exec(compile(src,'p','exec'))
