/* Lossless C16 transport only. Scientific computations remain in c15-census.js. */
(()=>{'use strict';
const ROOT=new URL('runtime/v1/',document.currentScript.src),M='bolivia-c16-columns-v1';
let indexPromise;const sharedCache=new Map();
async function json(path,expected){
 const r=await fetch(new URL(path,ROOT));if(!r.ok)throw Error('C16 HTTP '+r.status+': '+path);
 const buf=await r.arrayBuffer();
 if(expected){const hash=[...new Uint8Array(await crypto.subtle.digest('SHA-256',buf))].map(b=>b.toString(16).padStart(2,'0')).join('');if(hash!==expected)throw Error('C16 corrupt asset: '+path);}
 return JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(buf));
}
function decode(block,dictionary){
 const fail=msg=>{throw Error('C16 invalid block: '+msg)};
 if(block?.schema!==M)fail('unsupported schema');
 const n=block.length;if(!Number.isSafeInteger(n)||n<0||!Array.isArray(block.columns)||!Array.isArray(block.vectors)||block.columns.length!==block.vectors.length||new Set(block.columns).size!==block.columns.length)fail('dimensions');
 const columns=block.vectors.map(v=>{
  if(Object.hasOwn(v,'s')){if(Object.keys(v).length!==1||!dictionary?.columns||!Object.hasOwn(dictionary.columns,v.s))fail('missing dictionary');v=dictionary.columns[v.s];}
  let a;const keys=Object.keys(v).sort().join(',');
  if(keys==='c')a=Array(n).fill(v.c);
  else if(keys==='v')a=v.v;
  else if(keys==='d,i'){if(!Array.isArray(v.d)||!Array.isArray(v.i))fail('dictionary indices');a=v.i.map(i=>{if(!Number.isSafeInteger(i)||i<0||i>=v.d.length)fail('dictionary index');return v.d[i]});}
  else if(keys==='r'){a=[];for(const pair of v.r){if(!Array.isArray(pair)||pair.length!==2||!Number.isSafeInteger(pair[0])||pair[0]<1||a.length+pair[0]>n)fail('run');for(let j=0;j<pair[0];j++)a.push(pair[1]);}}
  else if(keys==='p'){if(!Array.isArray(v.p)||!v.p.length||n%v.p.length)fail('period');a=Array.from({length:n},(_,i)=>v.p[i%v.p.length]);}
  else fail('vector mode');
  if(!Array.isArray(a)||a.length!==n)fail('column length');return a;
 });
 const rows=Array.from({length:n},(_,i)=>Object.fromEntries(block.columns.map((k,j)=>[k,columns[j][i]])));
 return {...block.metadata,columns:block.columns,rows};
}
async function loadBlock(route){
 if(!indexPromise)indexPromise=json('index.json').then(x=>{if(x.schema!=='bolivia-c16-index-v1')throw Error('C16 unsupported index');return x});
 const index=await indexPromise,item=index.blocks[route];if(!item)throw Error('C16 unavailable block: '+route);
 if(index.dictionary.schema!=='bolivia-c16-shared-columns-v1')throw Error('C16 unsupported dictionary');
 const encoded=await json(item.path,item.sha256),dictionary={columns:{}};
 await Promise.all([...new Set(encoded.vectors.filter(v=>Object.hasOwn(v,'s')).map(v=>v.s))].map(async h=>{
  if(!/^[0-9a-f]{64}$/.test(h))throw Error('C16 corrupt column reference');
  if(!sharedCache.has(h))sharedCache.set(h,json('columns/'+h+'.json',h).catch(e=>{sharedCache.delete(h);throw e}));
  dictionary.columns[h]=await sharedCache.get(h);
 }));
 while(sharedCache.size>128)sharedCache.delete(sharedCache.keys().next().value);
 const t=performance.now(),out=decode(encoded,dictionary);performance.measure('c16-decode',{start:t,end:performance.now()});return out;
}
window.C16={loadBlock,decode};
})();
