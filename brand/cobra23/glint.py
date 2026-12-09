import logo2
D=logo2.D
E=(12.92,12.18); F=(3.45,12.5)
GL={'dot (now)':lambda c,s,g:f'<circle cx="{c[0]+.75*s}" cy="{c[1]-1.5*s}" r="{.55*s:.2f}" fill="{g}"/>',
    'large dot':lambda c,s,g:f'<circle cx="{c[0]+.7*s}" cy="{c[1]-1.35*s}" r="{.82*s:.2f}" fill="{g}"/>',
    'double dot':lambda c,s,g:f'<circle cx="{c[0]+.75*s}" cy="{c[1]-1.5*s}" r="{.6*s:.2f}" fill="{g}"/><circle cx="{c[0]-.35*s}" cy="{c[1]+.6*s}" r="{.27*s:.2f}" fill="{g}"/>',
    'sliver':lambda c,s,g:f'<ellipse cx="{c[0]+.55*s}" cy="{c[1]-1.1*s}" rx="{.26*s:.2f}" ry="{1.05*s:.2f}" transform="rotate(32 {c[0]+.55*s} {c[1]-1.1*s})" fill="{g}"/>'}
def eyes(glint,eye,gcol='#F2F6F7'):
    g=GL[glint]
    return (f'<path d="{D["eye"]}" fill="{eye}"/><path d="{D["far"]}" fill="{eye}"/>'
            +g(E,1,gcol)+g((F[0]-.3,F[1]),.75,gcol))
def build(th,glint,eye,P,gcol='#F2F6F7'):
    import wrap
    T=logo2.TH[th]; svg=wrap.logo(th,**P)
    old=f'<path d="{D["eye"]}" fill="{T["eye"]}"/><path d="{D["far"]}" fill="{T["eye"]}"/>'
    return svg.replace(old,eyes(glint,eye,gcol))
