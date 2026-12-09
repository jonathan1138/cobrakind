import logo2
D=logo2.D
E=(12.92,12.18); F=(3.45,12.5); AX=-58.2
def eyes(var,T):
    dk=T['eye']; pale='#E4EEF0'
    clipF=f'<clipPath id="cf"><path d="{D["far"]}"/></clipPath><clipPath id="ce"><path d="{D["eye"]}"/></clipPath>'
    if var=='dark almond (now)':
        return f'<path d="{D["eye"]}" fill="{dk}"/><path d="{D["far"]}" fill="{dk}"/>'
    if var=='slit pupils':
        pe=f'<ellipse cx="{E[0]}" cy="{E[1]}" rx=".5" ry="2.9" transform="rotate(32 {E[0]} {E[1]})" fill="{dk}"/>'
        pf=f'<ellipse cx="{F[0]+.25}" cy="{F[1]}" rx=".34" ry="2.2" transform="rotate(8 {F[0]} {F[1]})" fill="{dk}"/>'
        return f'<defs>{clipF}</defs><path d="{D["eye"]}" fill="{pale}"/><path d="{D["far"]}" fill="{pale}"/><g clip-path="url(#ce)">{pe}</g><g clip-path="url(#cf)">{pf}</g>'
    if var=='narrow':
        t=lambda c:f'translate({c[0]} {c[1]}) rotate({AX}) scale(1 .5) rotate({-AX}) translate({-c[0]} {-c[1]})'
        return f'<path d="{D["eye"]}" fill="{dk}" transform="{t(E)}"/><path d="{D["far"]}" fill="{dk}" transform="translate({F[0]} {F[1]}) scale(.7 .6) translate({-F[0]} {-F[1]})"/>'
    if var=='small round':
        return f'<defs>{clipF}</defs><circle cx="{E[0]-.2}" cy="{E[1]+.3}" r="1.25" fill="{dk}"/><g clip-path="url(#cf)"><circle cx="{F[0]+.3}" cy="{F[1]+.2}" r="1.05" fill="{dk}"/></g>'
    if var=='dark with glint':
        return f'<path d="{D["eye"]}" fill="{dk}"/><path d="{D["far"]}" fill="{dk}"/><circle cx="{E[0]+.75}" cy="{E[1]-1.5}" r=".55" fill="#F2F6F7"/><circle cx="{F[0]+.45}" cy="{F[1]-1.3}" r=".42" fill="#F2F6F7"/>'
    if var=='pale, no pupil':
        return f'<path d="{D["eye"]}" fill="{pale}"/><path d="{D["far"]}" fill="{pale}"/>'
VARS=['dark almond (now)','slit pupils','narrow','small round','dark with glint','pale, no pupil']
