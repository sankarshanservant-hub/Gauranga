// Раскадровка серии 1 в цифрах. Менять здесь: d — секунды, cam — откуда [куда, угол], set — что происходит (u — 0..1 внутри плана, t — секунды плана).
import R from './rhythm.json';
import {PR} from './profile.js';
export const lerp=(a,b,k)=>a+(b-a)*k,cl=x=>Math.max(0,Math.min(1,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
// высота руки над ударом: 0 в миг удара
export const strike=T=>{const p=((T%R.period)+R.period)%R.period,h=[...R.hits,R.period];let i=0;while(p>=h[i+1])i++;const g=h[i+1]-h[i],q=(p-h[i])/g;return Math.pow(Math.sin(Math.PI*Math.pow(q,.8)),.9)*(g/.4)};
const talk=(t,a,b)=>t<a||t>b?0:cl(.28+.38*Math.sin(t*19)+.3*Math.sin(t*31+1));
const sing=(T,k)=>.45+.3*Math.sin(T*2.6+k)+.12*Math.sin(T*6.3+k*3);
export const DOOR=[0,1.3,-2.6];
const PM=[-.55,.35],PB=[.5,.25],PO=[.72,.72];
// исходные позы в доме
function house(a,T,o={}){const{mus,boy,mom,old,s1,s2,s3}=a,bow=o.bow||0;
 mus.place(...PM,Math.PI-.05);boy.place(...PB,Math.PI+.1);mom.place(...PO,Math.PI+.15);old.place(-1.25,.72,2.5);s1.place(-1.4,-.35,1.75);s2.place(1.4,-.25,-1.75);s3.place(.02,1.3,Math.PI);
 const all=[mus,old,s1,s2,s3,mom,boy];all.forEach((f,i)=>{f.lean(.06+bow*.16+.012*Math.sin(T*1.3+i));f.look(0,.08+bow*.52);f.face({open:bow?.35:.95,mouth:o.sing?sing(T,i):0})});
 if(o.sing){for(const[f,k]of[[old,1],[s1,2],[s3,3]]){const c=.045+.05*strike(T);f.arm(-1,[-c,.42,.28],[.1,.75,.6],[1,0,0],'flat');f.arm(1,[c,.42,.28],[-.1,.75,.6],[-1,0,0],'flat')}all.forEach((f,i)=>f.look(.07*Math.sin(T*2.6+i),.02-.05*Math.sin(T*5.2)))}}
function drumLap(a,T,play=1,lift=0){a.drum.visible=true;a.drum.parent!==a.S&&a.S.add(a.drum);const ry=Math.PI-.05,c=Math.cos(ry),s=Math.sin(ry),W=(x,y,z)=>[PM[0]+x*c+z*s,y,PM[1]-x*s+z*c];
 a.drum.position.set(...W(0,.315,.235));a.drum.rotation.set(0,ry,0);const h=play*strike(T)+lift,h2=play*strike(T+.2)*.7+lift;
 a.mus.arm(-1,[-.318-h*.13,.315+h*.05-.02,.16+.01],[.05-h*.25,.28,1],[1,0,.0],'flat');a.mus.arm(1,[.318+h2*.11,.3,.165],[-.05,.3,1],[-1,0,0],'flat')}
const knee=(a,T,k=1)=>a.boy.arm(-1,[-.25,.212+.11*k*strike(T),.13],[-.18,-.25-.25*strike(T)*k,1],[0,-1,-.1],'flat');
const broken=(a,t)=>{a.sh.g.visible=true;a.sh.L.forEach(o=>{const q=o.userData,k=ss(0,.45,t),dmp=Math.exp(-t*2.2),w=q.a*dmp*Math.sin(t*q.w*1.6);o.position.set(q.x*(.35+.65*k),q.y+.3*Math.max(0,.4-t)*Math.sin(t*8)+Math.abs(w)*.02,q.z*(.3+.7*k));o.rotation.set(q.r[0]+w+(1-k)*3,q.r[1]+(1-k)*2,q.r[2]+w*.6)})};
const kaziDoor=(a,z=-2.12)=>{a.kazi.place(0,z,0);a.kazi.face({open:.72,frown:.5,brow:-.2});a.kazi.look(0,.12)};
const holdDrum=(a,x,y,z,ry,rz=0)=>{a.drum.visible=true;a.drum.position.set(x,y,z);a.drum.rotation.set(0,ry,rz);a.kazi.gripEnds(a.drum,[0,.35,1])};
// черепок: где лежит на полу и как рука берёт его
const TAKE=[.749,.046,-.057],grab=(a,l=0,pose='grip',d=[0,0,0])=>a.boy.arm(-1,[TAKE[0]+d[0],TAKE[1]+l+d[1],TAKE[2]+d[2]],[0,0,-1],[0,-1,0],pose,true);
const shFloor=a=>{a.hero.visible=true;grab(a);a.boy.holdShard(a.hero)};
const shTap=(a,T,amp=1)=>{const h=strike(T)*amp,L=a.lampPos;a.boy.place(PB[0],PB[1],Math.PI+.12);a.boy.lean(.34);const C=[L[0]+.06,L[1]+.084+h*.07,L[2]+.004],F=[-.12,-.2-h*.1,-1],n=[.45-h*.25,-.85,.1];
 let w=[.495,.155+h*.07,-.083];for(let i=0;i<2;i++){a.boy.arm(-1,w,F,n,'grip',true);a.boy.g.updateMatrixWorld(true);const p=a.boy.shardTip().toArray();w=w.map((v,k)=>v+C[k]-p[k])}a.boy.arm(-1,w,F,n,'grip',true);
 a.boy.arm(1,[.22,.2,.16],[-.1,-.1,1],[0,-1,0],'rest');a.hero.visible=true;a.boy.holdShard(a.hero);a.lampJ=Math.exp(-(((T%.2)+.2)%.2)*9)*(h<.25?1:0)};
const H='ДОМ. ВЕЧЕР',D='КАЗИ В ДВЕРЯХ',Z='ЗАПРЕТ',N='В ТЕМНОТЕ',U='УЛИЦА. НОЧЬ';
// fire — свет факелов из двери, lamp — лампа, fill — мягкая подсветка у камеры, key — [место, цель, сила, цвет]
export const SHOTS=[
{d:2.5,sc:H,cam:(u)=>[[.33-.04*u,.56,-.12],[-.24,.33,.13],31],lamp:1,fire:u=>ss(.35,.95,u)*1.1,set(a,T){house(a,T,{sing:1});drumLap(a,T);knee(a,T)}},
{d:1.5,sc:H,cam:u=>[[.92,.47,-.36],[.67,.17,.1],30],lamp:1,fire:()=>.5,fill:.5,set(a,T){house(a,T,{sing:1});drumLap(a,T);knee(a,T)}},
{d:2,sc:H,cam:u=>[[.3-.03*u,.7,-.72],[.61,.7,.48],29],lamp:1,fire:u=>.6+.4*u,fill:.5,set(a,T,u){house(a,T,{sing:1});drumLap(a,T);knee(a,T);a.boy.look(.1+.06*Math.sin(T*5.2),-.06);a.boy.face({open:.12,mouth:sing(T,1)*.9,smile:.5,brow:.35});a.mom.lookAt(-.1,1.15,-2.5,1);a.mom.face({open:1.12+.1*u,mouth:.0,brow:.75*ss(.1,.5,u),sad:.8,gx:-.1})}},
{d:1.5,sc:H,cam:u=>[[.27,.53,-.1],[-.24,.34,.14],27],lamp:1,fire:()=>1.1,set(a,T,u,t){house(a,T,{sing:1});drumLap(a,0,0,.62+.03*Math.sin(t*14)*(1-u));knee(a,T)}},
{d:2,sc:H,cam:u=>[[-.72,.9,-.2-.03*u],[-1.22,.86,.7],26],lamp:1,fire:()=>1.2,fill:.5,set(a,T,u){house(a,T);a.old.place(-1.25,.72,2.62);a.old.lookAt(0,1.45,-2.4,ss(.15,.6,u));a.old.face({open:.55+.55*ss(.15,.5,u),mouth:(1-ss(.2,.62,u))*.7,brow:ss(.2,.6,u)*.6,sad:.6});const c=.05+.05*(1-u);a.old.arm(-1,[-c,.4,.28],[.1,.75,.6],[1,0,0],'flat');a.old.arm(1,[c,.4,.28],[-.1,.75,.6],[-1,0,0],'flat')}},
{d:2,sc:H,cam:u=>[[.92,.45,-.34],[.67,.17,.1],28-1.5*u],lamp:1,fire:()=>1.2,fill:.5,set(a,T){house(a,T,{bow:.6});drumLap(a,0,0,.1);knee(a,T)}},
{d:1.5,sc:H,cam:u=>[[.92,.45,-.34],[.67,.17,.1],27],lamp:1,fire:()=>1.2,fill:.5,set(a,T,u){house(a,T,{bow:.6});drumLap(a,0,0,.1);const k=ss(.05,.4,u);knee(a,T,1-k);a.mom.place(.8,.6,Math.PI+.2);a.mom.lean(.3);a.mom.arm(-1,mix([1.02,.42,.3],[.695,.212,.215],k),[-.1,-.3,-1],[0,-1,.1],'flat',true)}},
{d:3,sc:D,cam:u=>[[.1,.5,.75-.1*u],[0,1.2,-2.3],47],lamp:.7,fire:()=>1.5,set(a,T){house(a,T,{bow:1});drumLap(a,0,0,.1);kaziDoor(a);}},
{d:2.5,sc:D,cam:u=>[[.16,1.5,-.95-.06*u],[0,1.52,-2.1],29],lamp:.5,fire:()=>1.3,key:[[1.1,1.9,-.9],[0,1.6,-2.1],3.2,'#ffb069'],sub:'На чью силу вы надеетесь?',set(a,T,u,t){house(a,T,{bow:1});kaziDoor(a);a.kazi.look(.05-.1*u,.2-.06*u);a.kazi.face({open:.68,gy:.2,gx:-.05,frown:.55,brow:-.1,mouth:talk(t,.35,1.9)})}},
{d:2,sc:D,cam:u=>[[.1,2.1,-1.7],[-.02,.25,.35],52],lamp:1.1,fire:()=>1.3,set(a,T){house(a,T,{bow:1});drumLap(a,0,0,.05);a.old.look(0,.75);a.s3.look(0,.7)}},
{d:2.5,sc:D,cam:u=>[[.3,1.1,.5],[-.45,.36+.07*u,.0],44],hemi:1.6,lamp:1,fire:()=>.6,fill:1.6,set(a,T,u){house(a,T,{bow:.8});a.boy.g.visible=false;drumLap(a,0,0,.05);const l=.16*ss(.5,1,u),gr=ss(0,.32,u),rl=ss(.62,.9,u);a.drum.position.y+=l;const d=a.drum.position;a.kazi.place(-.53,-.44,0);a.kazi.g.position.y=-.62;a.kazi.gripEnds(a.drum,[0,-.45,1],{away:.11*(1-gr),up:.1*(1-gr)});

  // музыкант держит корпус снизу, потом отпускает
  for(const s of[-1,1])a.mus.arm(s,[s*(.13+rl*.07),d.y-PR(s*.45)-.022-rl*(l+.01),.185-rl*.01],[0,.12,1],[0,1,0],'rest')}},
{d:3,sc:D,cam:u=>[[.3-.06*u,1.38,-.08],[.04,1.33,-1.75],50],lamp:.5,fire:()=>1.7,key:[[-.75,1.75,-.55],[.05,1.45,-1.75],3.6,'#ffa860'],set(a,T,u){house(a,T,{bow:1});a.kazi.place(-.04,-1.9,.25);a.kazi.look(.08,.46);a.kazi.face({open:.62,gy:.3,frown:.12,brow:.25});const r=-.15+.8*ss(.1,.85,u);holdDrum(a,.04,1.27,-1.52,r,.12*Math.sin(u*3))}},
{d:1.5,sc:D,cam:u=>[[.06,1.02,.6],[0,1.5,-1.95],37],hemi:.25,lamp:.15,fire:()=>.5,back:1,set(a,T,u){house(a,T,{bow:1});a.kazi.place(0,-1.95,0);const k=ss(0,.6,u);a.drum.visible=true;const y=lerp(1.45,1.88,k),z=lerp(-1.62,-1.8,k);a.drum.position.set(0,y,z);a.drum.rotation.set(0,0,0);a.kazi.gripEnds(a.drum,[0,1,.25+.5*(1-k)]);a.kazi.look(0,-.1*k)}},
{d:1,sc:D,cam:u=>[[.34,.66,-.5],[.5,.64,.2],23],lamp:1,fire:()=>1.3,fill:.5,set(a,T,u,t){house(a,T,{bow:.4});const k=ss(.12,.2,u)*(1-.45*ss(.3,1,u));a.boy.lean(.02-.12*k);a.boy.look(0,.1-.1*k);a.boy.face({open:k>.5?.05:1.1+.3*ss(.3,1,u),brow:.9,sad:.8*k+.3,mouth:.1*k})}},
{d:2,sc:D,cam:u=>[[.25,.48,-.75],[.03,.08,-2.1],32],lamp:1,fire:()=>1.6,key:[[.7,1,-.5],[0,.05,-2.1],3,'#ffb877'],set(a,T,u,t){house(a,T,{bow:1});kaziDoor(a,-2.75);broken(a,t+.18);a.hero.visible=true;a.hero.position.set(.12+.1*t,.05,-2.1+.34*t);a.hero.rotation.set(t*4.2,.4,.3)}},
{d:3,sc:D,cam:u=>[[.12,1.72,2.25],[0,.98,-1.9],58],hemi:1.5,lamp:1.2,fire:()=>1.5,set(a,T){house(a,1,{bow:1});kaziDoor(a,-2.3);broken(a,9);a.hero.visible=true;a.hero.position.set(.35,.03,-1.2);a.hero.rotation.set(0,.5,0);a.still=1}},
{d:2,sc:D,cam:u=>[[1.1,.46,-.72],[.7,.085,-.06],27],lamp:1,fire:()=>1.2,fill:.4,set(a,T,u,t){house(a,T,{bow:.7});a.boy.arm(-1,[-.25,.2,.12],[-.1,-.2,1],[0,-1,0],'rest');const k=1-Math.pow(1-cl(u/.72),2),w=u>.72?.25*Math.exp(-(t-1.44)*7)*Math.sin((t-1.44)*26):0;shFloor(a);const e=a.hero.position;e.x+=-.2*(1-k);e.z+=-.85*(1-k);e.y+=.025*(1-k);a.hero.rotateOnWorldAxis(a.X,-5.6*(1-k)+w);a.boy.arm(-1,[-.25,.2,.12],[-.1,-.2,1],[0,-1,0],'rest')}},
{d:3.5,sc:Z,cam:u=>[[.12,.86,-.75-.06*u],[0,1.47,-2.1],35],lamp:.6,fire:()=>1.3,key:[[1,1.7,-.9],[0,1.5,-2.1],3,'#ffb069'],sub:'Сегодня прощаю. | Услышу ещё раз —',set(a,T,u,t){house(a,T,{bow:1});kaziDoor(a);a.kazi.look(.1-.2*ss(.3,.7,u),.16);a.kazi.face({open:.66,gy:.25,frown:.35,mouth:talk(t,.3,1.45)+talk(t,1.9,3.2)})}},
{d:1.5,sc:Z,cam:u=>[[.25,.72,-.85],[.6,.6,.42],30],lamp:1,fire:()=>1.2,fill:.5,sub:'— отниму всё.',set(a,T,u){house(a,T,{bow:.3});const k=ss(0,.6,u);a.mom.place(.74,.56,Math.PI+.25);a.mom.lean(.12);a.mom.look(.05,.3);a.mom.face({open:.8,brow:.7,sad:1});a.boy.lean(-.06,-.05*k);a.boy.look(0,-.03);a.boy.face({open:1.15,brow:.8,sad:.7,gy:-.15});a.mom.arm(1,mix([.36,.5,.3],[.375,.36,.2],k),[.5,.15,-.7],[.5,-.2,.8],'rest',true);a.mom.arm(-1,[.72,.44,.2],[-.5,.2,-.6],[-.4,-.3,.8],'rest',true)}},
{d:2.5,sc:Z,cam:u=>[[.5,1.55,-.95],[0,1.48,-2.1],30],lamp:.5,fire:()=>1.5,key:[[1.2,1.8,-.9],[0,1.55,-2.1],2.6,'#ffb069'],sub:'И дом, и касту.',set(a,T,u,t){house(a,T,{bow:1});a.kazi.place(0,-2.2,lerp(1.75,2.15,ss(.6,1,u)));a.kazi.look(lerp(-1.05,-.3,ss(.68,1,u)),.1);a.kazi.face({open:.62,gx:-.3*(1-ss(.68,1,u)),frown:.3,mouth:talk(t,.25,1.55)})}},
{d:2.5,sc:Z,cam:u=>[[.05,.75,1.0],[0,1.1,-2.4],45],lamp:.45,fire:u=>1.4*(1-ss(.1,.95,u))+.03,set(a,T,u,t){house(a,T,{bow:1});drumLap(a,0,0,0);a.drum.visible=false;const z=-3-t*1.1;a.kazi.place(0,z,Math.PI);a.kazi.g.position.y=.015*Math.sin(t*11);a.g1.place(-.55,z-.9,Math.PI);a.g2.place(.55,z-1.1,Math.PI)}},
{d:2.5,sc:N,cam:u=>[[.15,1.0,-1.75],[.02,.5,.55],47],hemi:1.7,lamp:1.5,fire:()=>0,set(a,T,u){house(a,T);const{mus,boy,mom,old,s1,s2,s3}=a;mus.lookAt(...[.7,.8,.7]);old.lookAt(-.5,.8,.35);s1.lookAt(1.3,.8,-.2);s2.lookAt(-1.3,.8,-.3);s3.lookAt(-.5,.75,.3);mom.lookAt(-.5,.8,.3);boy.look(-.25,.5);mus.arm(-1,[-.16,.3,.24],[.6,.1,.6],[0,1,0],'rest');mus.arm(1,[.16,.3,.24],[-.6,.1,.6],[0,1,0],'rest');[mus,old,s1,s2,s3,mom].forEach(f=>f.face({open:.95,sad:.8,brow:.4}));shFloor(a);a.boy.arm(-1,[-.25,.205,.12],[-.18,-.12,1],[0,-1,0],'rest')}},
{d:2,sc:N,cam:u=>[[1.02,.5,-.62],[.73,.07,-.04],30],lamp:1.1,fire:()=>0,fill:.35,set(a,T,u){house(a,T);a.boy.lean(.25);const k=ss(.05,.5,u),l=.11*ss(.72,1,u),g=u>.58;if(g){grab(a,l);a.boy.holdShard(a.hero);a.hero.visible=true}else{shFloor(a);grab(a,.2*(1-k),k>.97?'grip':'rest',[-.02*(1-k),0,.17*(1-k)])}}},
{d:3,sc:N,cam:u=>[[.2,.42,-.68],[.405,.13,-.09],31-1.5*u],lamp:.8,fire:()=>0,fill:.35,set(a,T){house(a,T);shTap(a,T)}},
{d:2,sc:N,cam:u=>[[.2,.42,-.78],[.47,.5,.1],25],lamp:1.1,fire:()=>0,fill:.45,set(a,T,u){house(a,T);shTap(a,T);a.mom.g.visible=false;a.boy.look(.05,.16);a.boy.face({open:.95,gy:.3,brow:.5*ss(.1,.5,u),smile:.5*ss(.4,.9,u)})}},
{d:2,sc:N,cam:u=>[[.3,.56,-1.0],[.47,.23,-.02],32],lamp:1.1,fire:()=>0,fill:.4,sub:'Тише.',set(a,T,u){house(a,T);shTap(a,T);a.mom.place(1.1,.2,-1.75);a.mom.lean(.28);a.mom.lookAt(.45,.2,0);a.mom.arm(-1,mix([.95,.5,.1],[.62,.325,-.05],ss(.1,.9,u)),[-1,-.4,-.05],[-.2,-1,0],'flat',true)}},
{d:2.5,sc:N,cam:u=>[[.3,.56,-1.0],[.49,.19,-.02],31],lamp:1.1,fire:()=>0,fill:.4,set(a,T,u){house(a,T);shTap(a,T);a.mom.place(1.1,.2,-1.75);a.mom.lean(.28);a.mom.lookAt(.45,.2,0);const k=ss(.42,.88,u);a.mom.arm(-1,mix([.62,.32,-.05],[.74,.05,-.03],k),mix([-1,-.4,-.05],[-1,-.06,-.15],k),[-.1,-1,0],k>.6?'rest':'flat',true)}},
{d:2.5,sc:N,cam:u=>[[.42,.72,-.6],[.74,.79,.6],24-1*u],lamp:1.1,fire:()=>0,fill:.5,set(a,T,u){house(a,T);shTap(a,T);a.boy.g.visible=false;a.hero.visible=false;a.mom.lookAt(.45,.3,-.1,.8);a.mom.face({open:.72+.2*ss(.5,.9,u),gy:.15,brow:.45,sad:.9-.3*u})}},
{d:2.5,sc:U,cam:u=>[[.25,1.15,3.2],[0,1.25,-3],42],st:1,set(a,T,u,t){const z=-3.1+t*.95,w=t*5.6;a.kazi.place(0,z,0);walk(a.kazi,w);a.g1.place(.62,z-1.25,0);walk(a.g1,w+1)}},
{d:2,sc:U,cam:u=>[[.5,.4,1.35],[0,.14,0],27],st:1,key:[[.9,1.2,1.6],[0,.1,0],6,'#d8b08a'],set(a,T,u,t){const k=cl(t/1.05);const z=-.75*(1-k);a.kazi.place(0,z,0);walk(a.kazi,t<1.05?t*5.6+.4:0,t<1.05?1:0);a.g1.place(.7,z-1.3,0)}},
{d:2,sc:U,cam:u=>[[-.2,1.52,1.15],[0,1.63,0],27],st:1,key:[[-1.1,2.1,1],[0,1.6,0],1.6,'#9db8e8'],set(a,T,u){a.kazi.place(0,0,0);const k=ss(.25,.7,u);a.kazi.look(-.85*k,.04);a.kazi.g.rotation.y=-.35*k;a.kazi.face({open:.9+.15*k,gx:-.35*ss(.15,.35,u),frown:.5,brow:.1});a.g1.place(.5,-1.9,0)}},
{d:2.5,sc:U,cam:u=>[[.05*Math.sin(u*2),1.6,0],[.1,1.25,-6],46-1.5*u],st:1,empty:1,set(a){a.kazi.g.visible=false;a.g1.g.visible=false}},
{d:1.5,sc:U,cam:u=>[[.35,1.45,.25],[.62,1.5,-1.4],32],st:1,key:[[-.6,2,.2],[.6,1.5,-1.4],1.3,'#9db8e8'],set(a,T,u){a.kazi.g.visible=false;a.g1.place(.62,-1.4,-.1);a.g1.look(-.45+.25*ss(.3,.8,u),.06,.06);a.g1.face({open:.5-.35*ss(.5,.7,u)*(1-ss(.8,.95,u)),gx:-.2})}},
{d:10,sc:U,cam:(u,t)=>{const k=ss(3.6,7.2,t);return[[-.1*(1-k),lerp(1.6,1.5,k),lerp(.98,1.5,k)],[0,lerp(1.56,1.44,k),0],lerp(28,31,k)]},st:1,key:[[-1.2,2.1,1.2],[0,1.5,0],1.9,'#a9c0ea'],quiet:1,set(a,T,u,t){const k=a.kazi;k.place(0,0,0);a.g1.g.visible=false;
 const away=1-ss(1.2,2.4,t),dn=ss(3.5,5,t);k.look(-.55*away+.12*ss(2,3,t)*(1-dn),.02+.36*dn,.05*ss(.8,2,t)*(1-dn));
 k.face({open:.95+.25*ss(1.5,2.6,t)-.12*dn,gx:(-.3*away+.22*Math.sin(t*2.1)*ss(1.6,2.2,t)*(1-ss(3,3.5,t))),gy:.38*dn,frown:.55*(1-ss(1.5,3,t)),brow:.6*ss(2.3,3.6,t),sad:.75*ss(3,5.5,t),mouth:.1*ss(6.9,7.6,t)});
 const h=ss(4.4,6.9,t),b=.006*Math.sin(t*1.9);k.body.scale.set(1,1,1+b*2);k.arm(-1,mix(mix([-.27,.83,.06],[-.3,1.12,.3],ss(0,.55,h)),[-.075,1.315,.17],ss(.45,1,h)),mix([0,-1,.15],[.95,.22,-.1],h),mix([1,0,0],[.1,0,-1],h),'rest')}},
{d:2,sc:U,black:1,cam:()=>[[0,1.5,2],[0,1.5,0],30],st:1,set(){}},
];
function walk(f,w,k=1){f.feet.forEach((o,i)=>{const p=w+i*Math.PI;o.position.set((i?1:-1)*.09,Math.max(0,Math.sin(p))*.075*k,.05-Math.cos(p)*.17*k);o.rotation.x=-Math.max(0,Math.cos(p+2.4))*.3*k});f.g.position.y=Math.abs(Math.sin(w))*.018*k;f.lean(.02,.018*Math.sin(w)*k);for(const s of[-1,1])if(f.hold!==s)f.arm(s,[s*.25,.83,.06+.11*k*Math.sin(w+(s>0?0:Math.PI))],[0,-1,.25],[-s,0,0],'rest')}
let acc=0;SHOTS.forEach((s,i)=>{s.n=i+1;s.t0=acc;acc+=s.d});export const TOTAL=acc;
