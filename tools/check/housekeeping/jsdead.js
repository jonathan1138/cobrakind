// List top-level (and nested) function / const / let declarations whose name is never used anywhere else in index.html.
const fs=require('fs'),acorn=require('acorn'),walk=require('acorn-walk');
const html=fs.readFileSync(process.argv[2],'utf8');
const m=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].sort((a,b)=>b[1].length-a[1].length)[0];
const js=m[1],off=m.index+'<script>'.length;
const ast=acorn.parse(js,{ecmaVersion:'latest',ranges:true});
// count identifier uses (not declarations)
const uses=new Map(),decl=[];
const add=n=>uses.set(n,(uses.get(n)||0)+1);
walk.fullAncestor(ast,(node,state,anc)=>{
  if(node.type==='Identifier'){
    const p=anc[anc.length-2];
    if(p&&p.type==='FunctionDeclaration'&&p.id===node)return;
    if(p&&p.type==='VariableDeclarator'&&p.id===node)return;
    if(p&&p.type==='MemberExpression'&&p.property===node&&!p.computed)return;
    if(p&&p.type==='Property'&&p.key===node&&!p.computed&&!p.shorthand)return;
    add(node.name)}
});
walk.fullAncestor(ast,(node,st,anc)=>{
  if(node.type==='FunctionDeclaration'&&node.id)decl.push({name:node.id.name,kind:'function',a:node.start,b:node.end,depth:anc.length});
  if(node.type==='VariableDeclaration'&&node.declarations.length===1){const d=node.declarations[0];if(d.id.type==='Identifier')decl.push({name:d.id.name,kind:node.kind,a:node.start,b:node.end,depth:anc.length,init:d.init&&d.init.type})}
});
// a name is dead if it has no uses as an identifier AND its word appears only once in the whole HTML text (covers onclick="name()" strings)
const words=new Map();for(const w of html.match(/[A-Za-z_$][\w$]*/g))words.set(w,(words.get(w)||0)+1);
const dead=decl.filter(d=>!uses.get(d.name)&&(words.get(d.name)||0)<=1);
let bytes=0;for(const d of dead)bytes+=d.b-d.a;
console.log(JSON.stringify({decls:decl.length,dead:dead.length,bytes}));
for(const d of dead)console.log(d.kind.padEnd(8),d.name.padEnd(28),String(d.b-d.a).padStart(7),'depth',d.depth,d.init||'');
fs.writeFileSync('/tmp/jsdead.json',JSON.stringify({off,dead}));
