// function declarations defined twice in the same scope (the earlier one never runs), and functions wrapped by reassignment
const fs=require('fs'),acorn=require('acorn'),walk=require('acorn-walk');
const html=fs.readFileSync(process.argv[2],'utf8');
const m=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].sort((a,b)=>b[1].length-a[1].length)[0];
const js=m[1];const ast=acorn.parse(js,{ecmaVersion:'latest'});
const dups=[];
walk.full(ast,node=>{const B=node.type==='Program'||node.type==='BlockStatement'?node.body:null;if(!B)return;const seen={};
  B.forEach(st=>{if(st.type==='FunctionDeclaration'){if(seen[st.id.name])dups.push({name:st.id.name,first:seen[st.id.name],second:[st.start,st.end]});seen[st.id.name]=[st.start,st.end]}})});
console.log('duplicate function declarations',dups.length);dups.forEach(d=>console.log('  ',d.name,'first',d.first[1]-d.first[0],'bytes'));
const re=[];walk.full(ast,n=>{if(n.type==='AssignmentExpression'&&n.left.type==='Identifier'&&n.right.type==='FunctionExpression')re.push(n.left.name)});
const c={};re.forEach(n=>c[n]=(c[n]||0)+1);console.log('functions re-wrapped by assignment',JSON.stringify(c));
fs.writeFileSync('/tmp/jsdup.json',JSON.stringify({off:m.index+'<script>'.length,dups}));
