// Static-site build check; no packages, network calls or statistics are required.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=__dirname;
async function digest(file){const h=crypto.createHash('sha256');for await(const chunk of fs.createReadStream(file))h.update(chunk);return h.digest('hex');}
(async()=>{const manifest=JSON.parse(fs.readFileSync(path.join(root,'RELEASE_MANIFEST.json'),'utf8'));let count=0;
 for(const [name,item] of Object.entries(manifest)){const file=path.join(root,name);if(!fs.existsSync(file)||fs.statSync(file).size!==item.bytes)throw Error('Missing/incomplete asset (check Git LFS hydration): '+name);if(await digest(file)!==item.sha256)throw Error('Changed asset or LFS pointer instead of payload: '+name);count++;}
 for(const panel of ['PanelAMC','Panel339','Panel343'])if(!fs.existsSync(path.join(root,panel,'index.html')))throw Error('Missing architecture '+panel);
 const links=JSON.parse(fs.readFileSync(path.join(root,'downloads.json'),'utf8'));for(const link of links)if(!fs.existsSync(path.join(root,link.path)))throw Error('Missing download '+link.path);
 console.log('PASS static publication build: '+count+' assets; '+links.length+' downloads; all three architectures. No scientific recomputation.');
})().catch(e=>{console.error(e.message);process.exitCode=1;});
