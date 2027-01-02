// Собирает всё в один файл dist/index.html (движок, сцена, звук внутри) — открывается двойным щелчком.
import{build}from'esbuild';import fs from'fs';import{execFileSync}from'child_process';
fs.mkdirSync('dist',{recursive:true});
const r=await build({entryPoints:['src/main.js'],bundle:true,minify:true,write:false,format:'iife'});
// в страницу кладём mp3: с m4a артефакт нельзя открыть людям вне организации
if(fs.existsSync('zvuk-seriya-1.m4a'))execFileSync('ffmpeg',['-y','-loglevel','error','-i','zvuk-seriya-1.m4a','-b:a','128k','dist/zvuk.mp3']);
const a=fs.existsSync('dist/zvuk.mp3')?'data:audio/mpeg;base64,'+fs.readFileSync('dist/zvuk.mp3').toString('base64'):'';
const js=r.outputFiles[0].text.replace(/<\/script/g,'<\\/script');
fs.writeFileSync('dist/index.html',fs.readFileSync('src/page.html','utf8').replace('__AUDIO__',()=>a).replace('__JS__',()=>js));
// для сервера студии: звук отдельным файлом рядом, иначе страница в репозитории весит вдвое больше
fs.writeFileSync('../zavod/scena.html',fs.readFileSync('src/page.html','utf8').replace('__AUDIO__','zvuk.mp3').replace('__JS__',()=>js));
console.log('dist/index.html',(fs.statSync('dist/index.html').size/1e6).toFixed(2)+' MB');

// времена планов — для звука
const q=await build({entryPoints:['src/shots.js'],bundle:true,write:false,format:'esm'});
const m=await import('data:text/javascript;base64,'+Buffer.from(q.outputFiles[0].text).toString('base64'));
fs.writeFileSync('dist/shots.json',JSON.stringify(m.SHOTS.map(s=>[s.n,s.t0,s.d])));
