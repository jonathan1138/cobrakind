window.mkgMock=v=>{let s=document.getElementById('mkgmock');if(!s){s=document.createElement('style');s.id='mkgmock';document.head.appendChild(s)}
const P='html body #app .mkg:is(#zz#zz#zz,div)',H='html body #app .mkg>.mkgh:is(#zz#zz#zz,div)',T='html body #app .mkgh>.mkgt:is(#zz#zz#zz,button)';
const base=`${T} b{color:var(--bone)!important}${T}{color:var(--bone)!important}${T} .pchev{color:var(--smoke)!important}`;
const C={
A:`${base}${P}+.mkg{margin-top:18px!important}
${H}{margin:0 -16px 4px!important;padding:9px 16px!important;background:rgba(255,255,255,.07)!important;border-top:1px solid var(--hair)!important;border-bottom:1px solid var(--hair)!important}
${T} b{font:700 16.5px 'Space Grotesk',sans-serif!important}
${T} span{font:700 11.5px Inter,sans-serif!important;color:var(--mist)!important;background:rgba(255,255,255,.12);border-radius:10px;padding:2px 8px}`,
B:`${base}${P}{border:1px solid var(--hair)!important;border-radius:12px!important;background:rgba(0,0,0,.22)!important;padding:0 8px 2px!important;margin:0 -6px 12px!important;overflow:hidden}
${H}{margin:0 -8px 2px!important;padding:10px 12px!important;background:rgba(255,255,255,.05)!important;border-bottom:1px solid var(--hair)!important}
${T} b{font:700 16px 'Space Grotesk',sans-serif!important}
${T} span{font:600 12px Inter,sans-serif!important;color:var(--smoke)!important}
html body #app .mkg .pcrow:last-child{border-bottom:0!important}`,
C:`${P}+.mkg{margin-top:24px!important}
${H}{padding:0 0 7px!important;margin-bottom:2px!important;border-bottom:1px solid var(--hair)!important}
${T} b{font:700 12px Inter,sans-serif!important;letter-spacing:.09em!important;text-transform:uppercase!important;color:var(--mist)!important}
${T} span{font:600 12px Inter,sans-serif!important;color:var(--smoke)!important}
${T} .pchev{color:var(--smoke)!important;width:13px!important;height:13px!important}`,
D:`${base}${P}+.mkg{margin-top:14px!important;padding-top:14px!important;border-top:2px solid var(--hair)!important}
${H}{padding:2px 0 8px!important;border-bottom:0!important}
${T} b{font:700 17.5px 'Space Grotesk',sans-serif!important;letter-spacing:-.01em}
${T} b::before{content:'';display:inline-block;width:4px;height:17px;border-radius:2px;background:var(--ckm);margin:0 10px -2px 0}
${T} span{font:700 11.5px Inter,sans-serif!important;color:var(--mist)!important;background:rgba(255,255,255,.12);border-radius:10px;padding:2px 8px}`};
s.textContent=(C[v]||'')+'html body #app .mkg>a.pcrow:nth-child(n+5){display:none!important}.tabbar{display:none!important}';return v};
