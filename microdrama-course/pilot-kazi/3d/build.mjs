// Собирает всё в один файл dist/index.html (движок, сцена, звук внутри) — открывается двойным щелчком.
import{build}from'esbuild';import fs from'fs';
fs.mkdirSync('dist',{recursive:true});
const r=await build({entryPoints:['src/main.js'],bundle:true,minify:true,write:false,format:'iife'});
const a=fs.existsSync('zvuk-seriya-1.m4a')?'data:audio/mp4;base64,'+fs.readFileSync('zvuk-seriya-1.m4a').toString('base64'):'';
const js=r.outputFiles[0].text.replace(/<\/script/g,'<\\/script');
fs.writeFileSync('dist/index.html',fs.readFileSync('src/page.html','utf8').replace('__AUDIO__',()=>a).replace('__JS__',()=>js));
console.log('dist/index.html',(fs.statSync('dist/index.html').size/1e6).toFixed(2)+' MB');

// времена планов — для звука
const q=await build({entryPoints:['src/shots.js'],bundle:true,write:false,format:'esm'});
const m=await import('data:text/javascript;base64,'+Buffer.from(q.outputFiles[0].text).toString('base64'));
fs.writeFileSync('dist/shots.json',JSON.stringify(m.SHOTS.map(s=>[s.n,s.t0,s.d])));
