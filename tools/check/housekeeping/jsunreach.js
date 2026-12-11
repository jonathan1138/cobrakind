// statements that follow an unconditional return/throw in the same block
const fs=require('fs'),acorn=require('acorn'),walk=require('acorn-walk');
const html=fs.readFileSync(process.argv[2],'utf8');
const m=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].sort((a,b)=>b[1].length-a[1].length)[0];
const js=m[1],off=m.index+'<script>'.length;
const ast=acorn.parse(js,{ecmaVersion:'latest'});const out=[];
walk.full(ast,node=>{
  if(node.type!=='BlockStatement')return;
  const B=node.body;const i=B.findIndex(s=>s.type==='ReturnStatement'||s.type==='ThrowStatement');
  if(i>=0&&i<B.length-1){const rest=B.slice(i+1).filter(s=>s.type!=='FunctionDeclaration');if(rest.length)out.push({a:rest[0].start,b:B[B.length-1].end,txt:js.slice(B[i].start,B[i].end).slice(0,60),n:rest.length})}
});
let bytes=0;out.forEach(o=>{bytes+=o.b-o.a;console.log(String(o.b-o.a).padStart(6),o.n,'after:',o.txt.replace(/\n/g,' '),'| starts:',js.slice(o.a,o.a+70).replace(/\n/g,' '))});
console.log('total',out.length,bytes);fs.writeFileSync('/tmp/unreach.json',JSON.stringify({off,out}));
