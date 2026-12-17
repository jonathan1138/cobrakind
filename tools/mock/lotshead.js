(()=>{const bar=document.querySelector('body>#app .mplbar'),srt=bar.querySelector('.mplsort');if(bar.querySelector('.mkcsel'))return;
 const l=document.createElement('label');l.className='mkcsel';const s=document.createElement('select');
 [...document.querySelectorAll('body>#app .mplg .pill')].forEach(p=>{const o=document.createElement('option');o.textContent=p.dataset.mplg?p.firstChild.textContent.trim():'Every console';s.appendChild(o)});
 s.className=srt.querySelector('select').className;l.appendChild(s);bar.insertBefore(l,srt)})()
