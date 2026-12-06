// Offline integrity check for the isolated C16 deployment; no scientific recomputation.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=__dirname;
async function digest(file){const h=crypto.createHash('sha256');for await(const chunk of fs.createReadStream(file))h.update(chunk);return h.digest('hex');}
(async()=>{
 const manifest=JSON.parse(fs.readFileSync(path.join(root,'RELEASE_MANIFEST.json'),'utf8'));
 for(const [name,item] of Object.entries(manifest)){const file=path.join(root,name);if(!fs.existsSync(file)||fs.statSync(file).size!==item.bytes||await digest(file)!==item.sha256)throw Error('Runtime integrity failure: '+name);}
 const cfg=JSON.parse(fs.readFileSync(path.join(root,'vercel.json'),'utf8'));
 const direct=new Set((cfg.redirects||[]).map(x=>x.source));
 const links=JSON.parse(fs.readFileSync(path.join(root,'downloads.json'),'utf8'));
 for(const x of links)if(!fs.existsSync(path.join(root,x.path))&&!direct.has('/'+x.path))throw Error('Unresolved download route: '+x.path);
 if((cfg.redirects||[]).length+(cfg.headers||[]).length>2048)throw Error('Vercel route limit');
 console.log('PASS local runtime integrity: '+Object.keys(manifest).length+' files; '+links.length+' download routes. Planned external asset availability requires the separate C16 HTTP verification receipt.');
})().catch(e=>{console.error(e.message);process.exitCode=1;});
