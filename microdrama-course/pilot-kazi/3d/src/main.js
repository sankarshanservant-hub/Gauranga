import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {Figure} from './figures.js';
import * as K from './sets.js';
import {SHOTS,TOTAL} from './shots.js';
const q=new URLSearchParams(location.search),RENDER=q.has('render'),$=i=>document.getElementById(i);
const phone=!RENDER&&Math.min(screen.width,screen.height)<700,V=+q.get('w')||(phone?540:720);let W=V,HH=Math.round(W*16/9),wide=false;
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,HH,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.12;
const S=new THREE.Scene(),cam=new THREE.PerspectiveCamera(35,9/16,.03,60);
const house=new THREE.Group(),str=new THREE.Group();S.add(house,str);house.add(K.room());str.add(K.street());
const out=document.createElement('canvas').getContext('2d');
const F=o=>{const f=new Figure(o);S.add(f.g);return f};
const a={S,
 kazi:F({stand:1,skin:'#a8714a',cloth:'#414453',cloth2:'#7a2f22',turban:'#d8cdb6',beard:.045,beardC:'#3b342f',hair:'#241b16'}),
 boy:F({child:1,scale:.72,skin:'#b0764a',cloth:'#d9c79c',cloth2:'#c98a35',chadar:2,hairCap:1}),
 mom:F({sari:1,skin:'#a96f48',cloth:'#b4532f'}),
 mus:F({skin:'#9a6340',cloth:'#dccba4',cloth2:'#c98a35',chadar:1,shikha:1,tilak:1,mala:1,hair:'#1a120d'}),
 old:F({skin:'#a06c48',cloth:'#e0d3b4',cloth2:'#e0d3b4',chadar:1,shikha:1,tilak:1,mala:1,beard:.03,beardC:'#cfc6b6',hair:'#cfc6b6'}),
 s1:F({skin:'#8d5a3a',cloth:'#d3bd8c',hairCap:1,tilak:1,mala:1}),
 s2:F({skin:'#a87048',cloth:'#dccba4',cloth2:'#a8522e',chadar:1,hairCap:1,tilak:1,mala:1}),
 s3:F({skin:'#96603c',cloth:'#d8c89e',cloth2:'#d9b25a',chadar:1,shikha:1,tilak:1,mala:1,hair:'#1a120d'}),
 g1:F({stand:1,skin:'#96603e',cloth:'#5b4a34',cloth2:'#3b2f24',turban:'#7a4a2c',beard:.012,hair:'#17100c'}),
 g2:F({stand:1,skin:'#8a5838',cloth:'#4c4436',cloth2:'#3b2f24',turban:'#5d4a34',beard:.02,hair:'#17100c'}),
 drum:K.mridanga(),sh:K.shards(),hero:K.heroShard(),lampPos:[.36,0,-.12],lampJ:0,X:new THREE.Vector3(1,0,0)};
S.add(a.drum,a.hero);a.sh.g.position.set(0,0,-2.1);S.add(a.sh.g);
const lampO=K.lamp();lampO.rotation.y=-2.25;S.add(lampO);
const tor=[a.g1,a.g2].map((g,i)=>{const t=K.torch();g.g.add(t);g.hold=i?-1:1;t.position.set(g.hold*.34,1.42,.26);return t});
// свет
const hemi=new THREE.HemisphereLight('#5c6f9c','#3a2416',.35);S.add(hemi);
const L=new THREE.PointLight('#ffbd7c',1,9,1.15);L.castShadow=true;L.shadow.mapSize.set(512,512);L.shadow.bias=-.004;L.shadow.normalBias=.012;L.shadow.camera.near=.04;L.shadow.radius=3;S.add(L);
const spot=(c,ang,pen,sz)=>{const s=new THREE.SpotLight(c,0,16,ang,pen,1.5);s.castShadow=true;s.shadow.mapSize.set(sz,sz);s.shadow.bias=-.0012;s.shadow.normalBias=.015;s.shadow.camera.near=.2;S.add(s,s.target);return s};
const fire=spot('#ff9a55',.75,.6,1024),key=spot('#ffffff',.5,.8,512),fill=new THREE.PointLight('#ffd0a0',0,4,1.2);S.add(fill);
const moon=new THREE.DirectionalLight('#a3b6dd',2.6);moon.position.set(-3.5,6,-5);moon.castShadow=true;moon.shadow.mapSize.set(1024,1024);moon.shadow.bias=-.002;moon.shadow.normalBias=.03;Object.assign(moon.shadow.camera,{left:-7,right:7,top:8,bottom:-8,near:.1,far:22});S.add(moon,moon.target);
const tl=new THREE.PointLight('#ff8a3a',0,8,1.6);S.add(tl);
const fl=T=>1+.09*Math.sin(T*13.1)+.07*Math.sin(T*23.7+1)+.05*Math.sin(T*37.3+2);
const num=(v,...x)=>typeof v==='function'?v(...x):(v??0);
export let cur=SHOTS[0];const RAK={};// закреплённые ракурсы: номер плана -> {p: откуда, g: куда, f: угол}
function pose(T,free){const s=cur=SHOTS.find(s=>T<s.t0+s.d-1e-6)||SHOTS.at(-1),t=T-s.t0,u=t/s.d;
 for(const k in a)if(a[k]instanceof Figure){a[k].reset();a[k].g.visible=false}
 const inH=!s.st;house.visible=inH;str.visible=!inH;a.drum.visible=a.hero.visible=a.sh.g.visible=false;a.hero.scale.setScalar(.612);a.lampJ=0;a.still=0;a.kazi.body.scale.set(1,1,1);a.kazi.feet.forEach((f,i)=>{f.position.set((i?1:-1)*.09,0,.05);f.rotation.x=0});
 const vis=inH?['boy','mom','mus','old','s1','s2','s3',...(s.fire&&s.n>7&&s.n<22?['kazi']:[]),...([8,9,12,13,15,16,18,21].includes(s.n)?['g1','g2']:[])]:['kazi','g1'];vis.forEach(k=>a[k].g.visible=true);
 if(inH){a.g1.place(-.8,-3.4,.05);a.g2.place(.8,-3.6,-.05)}if([10,14,17,19].includes(s.n))a.kazi.g.visible=false;
 s.set(a,T,u,t);[a.g1,a.g2].forEach((g,i)=>g.arm(g.hold,[g.hold*.34,1.2,.2],[-g.hold*.9,.1,.5],[0,.15,1],'grip'));
 const Tf=a.still?1:T,f=fl(Tf),lp=num(s.lamp,u);lampO.visible=inH;lampO.position.set(...a.lampPos);const lf=lampO.userData.f;lf.scale.set(1,1+.1*(f-1)*5-.3*a.lampJ,1);lf.rotation.z=.12*Math.sin(Tf*7)*(.4+a.lampJ);
 L.visible=inH;const lw=lampO.localToWorld(new THREE.Vector3(0,.2,.1));L.position.copy(lw);L.intensity=1.25*lp*(1+(f-1)*.6-.18*a.lampJ);
 const fi=inH?num(s.fire,u):0;fire.visible=inH;fire.position.set(.35+.05*Math.sin(Tf*9),1.75,-4.3);fire.target.position.set(.1,.5,.4);fire.intensity=42*fi*f;
 // факелы за дверью
 tl.intensity=0;if(a.g1.g.visible){a.g1.g.updateMatrixWorld(true);tor[0].localToWorld(tl.position.set(0,.6,0));tl.intensity=(s.st?7:5)*f*(s.back?1.6:1)}else if(s.st&&!s.empty){tl.position.set(.9,1.9,-1.1);tl.intensity=(s.quiet?2.6:5)*f}else if(s.back){tl.position.set(.3,1.7,-3.3);tl.intensity=16*f}
 tor.forEach((t,i)=>{const o=t.userData.f;o.scale.set(1+.1*Math.sin(Tf*17+i),1+.18*Math.sin(Tf*12.3+i*2),1);o.rotation.z=.12*Math.sin(Tf*9+i)});
 moon.visible=!inH;hemi.intensity=inH?(s.hemi??1):2.3;hemi.color.set(inH?'#6c6f8c':'#7486ad');S.background=new THREE.Color(inH?(s.back?'#6b2f14':'#1d1216'):'#1a2540');S.fog=inH?null:new THREE.FogExp2('#1b2740',.07);
 const fx=RAK[s.n],c=fx?[fx.p,fx.g,fx.f]:s.cam(u,t),sh=a.still||fx?0:.006;K.cutaway(inH?house:str,cam,!!free);if(free===true){hemi.intensity+=inH?1.1:.8;S.background=new THREE.Color(inH?'#3a3330':'#2a3654')}if(!free){cam.position.set(c[0][0]+sh*Math.sin(T*.9),c[0][1]+sh*Math.sin(T*1.3+1),c[0][2]);cam.fov=c[2];cam.updateProjectionMatrix();cam.lookAt(...c[1])}
 key.intensity=s.key?s.key[2]*2.6:0;key.visible=!!s.key;if(s.key){key.position.set(...s.key[0]);key.target.position.set(...s.key[1]);key.color.set(s.key[3])}
 fill.intensity=(s.fill||0)*.5;fill.position.set(c[0][0],c[0][1]+.25,c[0][2]);S.updateMatrixWorld(true);return s}
let grain;{const g=document.createElement('canvas');g.width=g.height=256;const x=g.getContext('2d'),d=x.createImageData(256,256);for(let i=0;i<d.data.length;i+=4){const v=K.rnd()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=17}x.putImageData(d,0,0);grain=g}
let vg;
function paint(ctx,s,T,o={}){const w=ctx.canvas.width,h=ctx.canvas.height;const wd=w>h,b=Math.min(w,h);ctx.globalCompositeOperation='source-over';if(s.black){ctx.fillStyle='#000';ctx.fillRect(0,0,w,h);return}
 ctx.drawImage(r.domElement,0,0,w,h);if(o.clean)return;if(!vg){vg=wd?ctx.createRadialGradient(w/2,h*.48,w*.25,w/2,h*.5,w*.62):ctx.createRadialGradient(w/2,h*.45,h*.22,w/2,h*.48,h*.66);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.62)')}ctx.fillStyle=vg;ctx.fillRect(0,0,w,h);
 const k=Math.floor(T*12),gx=(k*97)%256,gy=(k*57)%256;ctx.globalCompositeOperation='overlay';ctx.save();ctx.translate(-gx,-gy);ctx.fillStyle=ctx.createPattern(grain,'repeat');ctx.fillRect(0,0,w+256,h+256);ctx.restore();ctx.globalCompositeOperation='source-over';
 const t=T-s.t0;if(s.n===35)return;let sub=o.nosub?null:s.sub;if(!o.nosub&&!sub&&(s.n===24||s.n===34))sub='[стук]';
 if(sub&&!(s.n===34&&t>2.6)&&t>.1){const z=b*.052;ctx.font=`600 ${z}px "Liberation Sans",Arial,sans-serif`;ctx.textAlign='center';ctx.textBaseline='middle';const ls=[];let l='';for(let p of sub.split(' ')){if(p==='|'){ls.push(l);l='';continue}const n=l?l+' '+p:p;if(ctx.measureText(n).width>w*.8){ls.push(l);l=p}else l=n}ls.push(l);ls.forEach((x,i)=>{const y=h*(wd?.87:.61)+(i-(ls.length-1)/2)*z*1.25;ctx.lineWidth=z*.2;ctx.lineJoin='round';ctx.strokeStyle='rgba(0,0,0,.8)';ctx.strokeText(x,w/2,y);ctx.fillStyle=sub[0]==='['?'#d9cdb8':'#fff';ctx.fillText(x,w/2,y)})}
 if(o.num){ctx.font=`500 ${b*.03}px Arial`;ctx.textAlign='left';ctx.textBaseline='top';ctx.fillStyle='rgba(255,255,255,.75)';ctx.fillText(`${s.n} · ${T.toFixed(1).replace('.',',')} с`,b*.04,b*.04)}
 if(o.zone&&wd){ctx.fillStyle='rgba(255,60,60,.16)';ctx.fillRect(0,0,w,h*.05);ctx.fillRect(0,h*.95,w,h*.05);ctx.fillRect(0,h*.05,w*.05,h*.9);ctx.fillRect(w*.95,h*.05,w*.05,h*.9);ctx.lineWidth=2;ctx.strokeStyle='rgba(120,255,160,.6)';ctx.strokeRect(w*.1,h*.1,w*.8,h*.68);ctx.strokeStyle='rgba(255,230,120,.7)';ctx.strokeRect(w*.12,h*.81,w*.76,h*.12)}else if(o.zone){ctx.fillStyle='rgba(255,60,60,.16)';ctx.fillRect(0,h*.667,w,h);ctx.strokeStyle='rgba(120,255,160,.6)';ctx.lineWidth=2;ctx.strokeRect(w*.04,h*.25,w*.92,h*.417);ctx.strokeStyle='rgba(255,230,120,.7)';ctx.strokeRect(w*.08,h*.58,w*.84,h*.06)}}
window.TOTAL=TOTAL;window.SHOTS=SHOTS;
if(RENDER){const c=out.canvas;c.width=W;c.height=HH;window.frame=(T,num,qq=.92,clean=0)=>{const s=pose(T);if(!s.black)r.render(S,cam);paint(out,s,T,{num,clean});return c.toDataURL('image/jpeg',qq).slice(23)};
 // четыре вида мриданги на сером фоне — образец формы для генератора
 window.drumRef=()=>{const s=new THREE.Scene(),cm=new THREE.PerspectiveCamera(24,4/3,.1,20);s.background=new THREE.Color('#b9b2a8');s.add(new THREE.HemisphereLight('#ffffff','#8a8078',2.2));const l=new THREE.DirectionalLight('#fff4e4',2.6);l.position.set(-2,4,4);s.add(l);
  for(const[x,y,ry]of[[-.38,.33,.55],[-.38,-.33,0],[.62,.33,-Math.PI/2],[.62,-.33,Math.PI/2]]){const d=K.mridanga();d.position.set(x,y,0);d.rotation.y=ry;s.add(d)}cm.position.set(.05,0,3.2);cm.lookAt(.05,0,0);r.setSize(1600,1200,false);r.render(s,cm);const u=r.domElement.toDataURL('image/jpeg',.93).slice(23);r.setSize(W,HH,false);return u};window.ready=1}
else{const c=$('v'),x=c.getContext('2d');c.width=W;c.height=HH;
 const format=v=>{wide=v;[W,HH]=v?[Math.round(V*16/9),V]:[V,Math.round(V*16/9)];c.width=W;c.height=HH;r.setSize(W,HH,false);cam.aspect=W/HH;cam.updateProjectionMatrix();vg=null;document.body.classList.toggle('w',v);$('f1').setAttribute('aria-pressed',!v);$('f2').setAttribute('aria-pressed',v);dirty=true};$('f1').onclick=()=>format(false);$('f2').onclick=()=>format(true);const au=$('au');let T=0,play=false,free=false,dirty=true,base=0;const oc=new OrbitControls(cam,c);oc.enabled=false;oc.minDistance=.25;oc.maxDistance=6.5;oc.maxPolarAngle=Math.PI*.515;oc.zoomSpeed=.8;
 // точка вращения не уходит за пределы места действия
 oc.addEventListener('change',()=>{const g=oc.target,h=!cur.st,q=[g.x,g.y,g.z];g.set(Math.max(h?-2.3:-1.4,Math.min(h?2.3:1.4,g.x)),Math.max(-.8,Math.min(3,g.y)),Math.max(h?-3.2:-8,Math.min(h?2.3:2,g.z)));cam.position.add(g.clone().sub(new THREE.Vector3(...q)));if(cam.position.y<.06)cam.position.y=.06;dirty=true});
 const host=window.parent!==window?window.parent:null,say=t=>{$('note').textContent=t};
 const ui=()=>{$('back').hidden=!free;$('lens').hidden=!free;$('fix').hidden=!RAK[cur.n];$('hint').hidden=free};
 const seek=v=>{T=Math.max(0,Math.min(TOTAL-.02,v));if(au.src)au.currentTime=T;base=performance.now()/1000-T;dirty=true},setPlay=v=>{play=v;$('p').textContent=v?'Пауза':'Смотреть';base=performance.now()/1000-T;if(au.src){if(v){au.currentTime=T;au.play().catch(()=>{})}else au.pause()}};
 const aim=()=>{const f=RAK[cur.n],g=f?[f.p,f.g,f.f]:cur.cam((T-cur.t0)/cur.d,T-cur.t0);cam.position.set(...g[0]);cam.fov=g[2];cam.updateProjectionMatrix();const d=new THREE.Vector3(...g[1]),w=d.clone().sub(cam.position);if(w.length()>2.5)d.copy(cam.position).addScaledVector(w.normalize(),2.5);oc.target.copy(d);oc.update()};
 const grab=()=>{if(free)return;setPlay(false);free=oc.enabled=true;aim();$('fov').value=cam.fov;ui();dirty=true},home=()=>{free=oc.enabled=false;say('');ui();dirty=true};
 c.addEventListener('pointerdown',grab,true);c.addEventListener('wheel',e=>{e.preventDefault();grab()},{capture:true,passive:false});
 // штатив: двигает камеру вместе с точкой, на которую она смотрит
 const held=new Set(),DIR={up:[0,1],dn:[0,-1],lt:[-1,0],rt:[1,0]};let was=0;
 const shift=dt=>{const v=new THREE.Vector3(),sp=dt*(cur.st?1.1:.8);for(const k of held){const[x,y]=DIR[k];if(x)v.addScaledVector(new THREE.Vector3(1,0,0).applyQuaternion(cam.quaternion),x*sp);v.y+=y*sp}v.y=Math.max(.08-cam.position.y,Math.min(3.2-cam.position.y,v.y));cam.position.add(v);oc.target.add(v);oc.update();dirty=true},push=k=>{grab();if(!held.size)was=performance.now();held.add(k)},rel=k=>held.delete(k);
 for(const k in DIR){const b=$(k);b.onpointerdown=e=>{e.preventDefault();b.setPointerCapture(e.pointerId);push(k)};b.onpointerup=b.onpointercancel=b.onlostpointercapture=()=>rel(k);b.oncontextmenu=e=>e.preventDefault();b.onclick=e=>{if(!e.detail){push(k);shift(.15);rel(k)}}}
 const KEY={ArrowUp:'up',ArrowDown:'dn',ArrowLeft:'lt',ArrowRight:'rt'};addEventListener('keydown',e=>{const k=KEY[e.key];if(k&&e.target.tagName!=='INPUT'){e.preventDefault();push(k)}});addEventListener('keyup',e=>KEY[e.key]&&rel(KEY[e.key]));addEventListener('blur',()=>held.clear());
 $('fov').oninput=e=>{cam.fov=+e.target.value;cam.updateProjectionMatrix();dirty=true};$('back').onclick=home;
 $('s').max=TOTAL;$('s').oninput=e=>{if(free)home();seek(+e.target.value)};$('p').onclick=()=>{if(!play){if(free)home();if(T>TOTAL-.1)seek(0)}setPlay(!play)};$('b').onclick=()=>{home();const i=cur.n-1;seek(SHOTS[Math.max(0,T-cur.t0<.4?i-1:i)].t0+.01)};$('n').onclick=()=>{home();seek(SHOTS[Math.min(SHOTS.length-1,cur.n)].t0+.01)};
 const go=(n,t,p,g,fv)=>{seek(SHOTS[n-1].t0+t);pose(T);setPlay(false);free=oc.enabled=true;cam.position.set(...p);cam.fov=fv;cam.updateProjectionMatrix();oc.target.set(...g);oc.update();$('fov').value=fv;ui();dirty=true};const room=()=>go(8,1.5,[1.0,2.25,2.4],[-.1,.55,-.75],60);$('g1').onclick=room;$('g2').onclick=()=>go(29,1.6,[1.1,1.75,2.2],[0,1.1,-2],50);$('g3').onclick=()=>go(34,2.6,[.55,1.62,1.25],[0,1.5,0],36);$('nu').onchange=$('z').onchange=()=>dirty=true;
 const n3=v=>v.toArray().map(q=>+q.toFixed(3)),view=()=>free?{p:n3(cam.position),g:n3(oc.target),f:+cam.fov.toFixed(1)}:null;
 // снимок без подписей, 1080x1920 или 1920x1080
 const snap=()=>{const s=pose(T,free&&'snap'),k=document.createElement('canvas');const[kw,kh]=wide?[1920,1080]:[1080,1920];k.width=kw;k.height=kh;vg=null;r.setSize(kw,kh,false);if(!s.black)r.render(S,cam);paint(k.getContext('2d'),s,T,{clean:1});r.setSize(W,HH,false);dirty=true;return new Promise(z=>k.toBlob(z,'image/jpeg',.93))};
 $('snap').onclick=async()=>{const b=await snap(),m={plan:cur.n,mesto:cur.sc,format:wide?'16:9':'9:16',t:+T.toFixed(2),kamera:view()||{p:n3(cam.position),g:cur.cam((T-cur.t0)/cur.d,T-cur.t0)[1],f:+cam.fov.toFixed(1)}};if(host){host.postMessage({zavod:'kadr',blob:b,meta:m},'*');say('Кадр передан заводу')}else{const u=URL.createObjectURL(b),e=document.createElement('a');e.href=u;e.download=`plan-${m.plan}.jpg`;e.click();setTimeout(()=>URL.revokeObjectURL(u),9e3)}};
 $('fix').onclick=()=>{delete RAK[cur.n];host?.postMessage({zavod:'sbros',plan:cur.n},'*');home()};
 if(host){addEventListener('message',e=>{if(e.source!==host||!e.data)return;const d=e.data;if(d.zavod==='rakursy'&&d.list){for(const k in RAK)delete RAK[k];for(const k in d.list){const f=d.list[k],ok=v=>Array.isArray(v)&&v.length===3&&v.every(Number.isFinite);if(f&&ok(f.p)&&ok(f.g)&&f.f>5&&f.f<100)RAK[k]={p:f.p,g:f.g,f:f.f}}ui();dirty=true}if(d.zavod==='plan'&&Number.isFinite(d.t)){home();seek(d.t);if(d.format)format(d.format==='16:9')}if(d.zavod==='tema')document.documentElement.dataset.theme=d.tema==='dark'?'dark':'light'});host.postMessage({zavod:'gotova'},'*')}
 let last=0;const loop=()=>{requestAnimationFrame(loop);if(held.size){const n=performance.now();shift(Math.min(.1,(n-was)/1000));was=n}if(play){T=(au.src&&!au.paused&&au.readyState>2)?au.currentTime:performance.now()/1000-base;if(T>=TOTAL){T=TOTAL-.02;setPlay(false)}dirty=true}if(!dirty)return;dirty=false;const s=pose(T,free);if(!s.black)r.render(S,cam);paint(x,s,T,{num:$('nu').checked,zone:$('z').checked,nosub:free});$('s').value=T;$('l').textContent=`План ${s.n} из ${SHOTS.length}. ${s.sc[0]+s.sc.slice(1).toLowerCase()}${RAK[s.n]?'. Ваш ракурс':''}`;if(last!==s.n){last=s.n;ui()}};$('load').remove();seek(13.9);ui();loop()}
