// Глиняные люди: голова, кисти, тело, одежда и «кости» рук.
import * as THREE from 'three';
import {mesh,clay,smin,smax,ell,cap,box,len} from './sdf.js';
const V=(x,y,z)=>new THREE.Vector3(x,y,z),cache={};
const once=(k,f)=>cache[k]??=f();
const M=(g,m)=>{const o=new THREE.Mesh(g,m);o.castShadow=o.receiveShadow=true;return o};

const headSkin=(x,y,z)=>{const ax=Math.abs(x);
 let d=ell(x,y,z,0,.03,-.012,.08,.094,.096);
 d=smin(d,ell(x,y,z,0,-.04,.022,.06,.075,.064),.035);
 d=smin(d,ell(ax,y,z,.036,-.026,.058,.024,.022,.024),.03);
 d=smin(d,ell(x,y,z,0,-.096,.056,.022,.018,.02),.03);
 d=smin(d,cap(ax,y,z,[.012,.031,.085],[.05,.028,.066],.01),.022);
 d=smax(d,-ell(ax,y,z,.032,.006,.1,.024,.015,.022),.014);
 d=smin(d,cap(x,y,z,[0,.022,.09],[0,-.02,.109],.0075,.0125),.012);
 d=smin(d,ell(ax,y,z,.011,-.024,.1,.008,.007,.009),.007);
 d=smin(d,ell(ax,y,z,.083,-.005,-.005,.01,.028,.018),.01);
 return smin(d,cap(x,y,z,[0,-.07,-.022],[0,-.2,-.035],.047,.052),.03)};
const headG=()=>once('head',()=>mesh(headSkin,[-.11,-.19,-.13],[.11,.14,.14],.0042));
const lipG=()=>once('lips',()=>mesh((x,y,z)=>{const ax=Math.abs(x);
 return smin(cap(ax,y,z,[0,-.0525,.0925],[.02,-.0555,.083],.0052,.003),cap(ax,y,z,[0,-.063,.091],[.017,-.0585,.083],.0062,.003),.002)},[-.03,-.075,.07],[.03,-.04,.105],.0022));
const hairG=()=>once('hair',()=>mesh((x,y,z)=>smax(ell(x,y,z,0,.036,-.018,.087,.1,.1)+.0016*Math.sin(x*420+z*160),-(y-.052+(z<0?.11*Math.min(1,-z/.05):-z*.28)),.012),[-.1,-.1,-.13],[.1,.15,.1],.0045));
const shikhaG=()=>once('shikha',()=>mesh((x,y,z)=>cap(x,y,z,[0,.1,-.075],[.01,-.02,-.135],.013,.007),[-.03,-.05,-.16],[.04,.13,-.04],.004));
const beardG=(L)=>once('beard'+L,()=>mesh((x,y,z)=>{const ax=Math.abs(x);
 let d=ell(x,y,z,0,-.082-L*.45,.04,.058,.05+L*.62,.05);d=smin(d,cap(ax,y,z,[.066,0,.012],[.05,-.07,.04],.012,.018),.03);
 d=smax(d,-ell(x,y,z,0,-.05,.11,.034,.03,.05),.012);
 d=smin(d,cap(ax,y,z,[.003,-.041,.103],[.036,-.062,.078],.0068,.0045),.004);
 return d+.0016*Math.sin(x*380+Math.sin(y*70)*1.5)},[-.09,-.16-L*1.1,-.03],[.09,.03,.13],.004));
const turbanG=()=>once('turban',()=>mesh((x,y,z)=>{
 let d=ell(x,y,z,0,.105,-.012,.098,.07,.11);d=smin(d,ell(x,y,z,0,.085,-.012,.114,.034,.122),.03);
 d=smax(d,-(y-.052-z*.05),.02);return d+.004*Math.sin((y+x*.55)*190)},[-.14,.03,-.15],[.14,.2,.13],.0048));
const veilG=()=>once('veil',()=>mesh((x,y,z)=>{
 let d=Math.abs(smin(ell(x,y,z,0,.035,-.02,.096,.108,.11),cap(x,y,z,[0,-.02,-.05],[0,-.2,-.06],.09,.13),.05))-.0072;
 d=smax(d,-ell(x,y,z,0,-.035,.13,.082,.115,.125),.01);return d+.0016*Math.sin(Math.atan2(x,z)*16)},[-.17,-.24,-.21],[.17,.16,.13],.0055));

const handG=(c)=>once('hand'+c,()=>{const F=[[.027,.066],[.0095,.075],[-.008,.07],[-.0245,.055]].map(([x,l])=>{
  const p=[[x,0,.086]];let a=c*.25;for(const[s,k]of[[.45,.6],[.31,1],[.24,.7]]){a+=c*k;const q=p.at(-1);p.push([q[0]+x*.12*(1-c*.6)*s,q[1]-Math.sin(a)*l*s*1.05,q[2]+Math.cos(a)*l*s*1.05])}return p});
 return mesh((x,y,z)=>{let d=box(x,y,z,0,0,.048,.037,.0135,.044,.0125);d=smin(d,cap(x,y,z,[0,0,-.01],[0,0,.03],.0215,.024),.02);
  d=smin(d,ell(x,y,z,.026,-.007,.032,.017,.013,.026),.014);
  for(const p of F){let e=1;for(let i=0;i<3;i++)e=Math.min(e,cap(x,y,z,p[i],p[i+1],.0092-i*.0008,.0084-i*.0008));d=smin(d,e,.006)}
  let t=cap(x,y,z,[.03,-.006,.03],[.058-c*.008,-.012-c*.012,.058],.0115,.0102);t=Math.min(t,cap(x,y,z,[.058-c*.008,-.012-c*.012,.058],[.064-c*.03,-.018-c*.022,.084],.0102,.0085));
  return smin(d,t,.01)},[-.055,-.08,-.03],[.085,.035,.18],.0031)});

const noise=(x,y,z)=>Math.sin(x*23+y*9)*Math.sin(y*17+z*21)*.5;
const seatSkin=(x,y,z)=>{const ax=Math.abs(x);let d=ell(x,y,z,0,.45,-.012,.165,.2,.108);d=smin(d,ell(x,y,z,0,.27,.005,.15,.15,.118),.06);
 d=smin(d,ell(ax,y,z,.165,.565,-.012,.065,.055,.06),.05);return smin(d,cap(x,y,z,[0,.58,-.02],[0,.72,-.02],.056,.05),.05)};
const seatG=()=>once('seat',()=>mesh(seatSkin,[-.26,.12,-.16],[.26,.74,.16],.0085));
const dhotiG=()=>once('dhoti',()=>mesh((x,y,z)=>{const ax=Math.abs(x);let d=ell(x,y,z,0,.13,-.02,.2,.15,.16);
 d=smin(d,cap(ax,y,z,[.1,.12,.02],[.31,.1,.2],.095,.078),.06);d=smin(d,cap(ax,y,z,[.31,.085,.2],[.02,.06,.31],.066,.05),.05);
 d=smax(d,y-.27,.03);return d+.0055*Math.sin(ax*55+z*38+Math.sin(y*20))},[-.43,-.03,-.22],[.43,.3,.42],.0105));
const chadarG=()=>once('chadar',()=>mesh((x,y,z)=>{let d=seatSkin(x,y,z)-.016;d=smax(d,-(y-.5-x*1.15+.16*Math.max(0,-z*6)),.02);
 d=smin(d,cap(x,y,z,[.19,.55,-.08],[.16,.15,-.13],.045,.06),.05);return d+.005*Math.sin((y*.8+x)*85)},[-.28,.05,-.22],[.3,.68,.2],.0085));
// детская накидка: закрывает плечи, грудь и спину
const shawlG=()=>once('shawl',()=>mesh((x,y,z)=>{let d=seatSkin(x,y,z)-.019;d=smax(d,-(y-.27-.13*Math.abs(x+.05)*1.5),.02);d=smax(d,y-.655,.025);d=smin(d,cap(x,y,z,[.15,.6,.05],[-.12,.47,.125],.04,.045),.04);return d+.005*Math.sin((y*.9+x*.7)*85)},[-.3,.2,-.22],[.3,.7,.24],.0085));
const sariG=()=>once('sari',()=>mesh((x,y,z)=>{const ax=Math.abs(x);let d=seatSkin(x,y,z)-.02;d=smin(d,ell(ax,y,z,.06,.45,.07,.06,.065,.055),.05);d=smax(d,y-.645,.03);
 d=smin(d,cap(x,y,z,[0,.6,-.1],[0,.12,-.15],.13,.17),.06);return d+.0045*Math.sin((y*.7-x)*80)},[-.3,.05,-.35],[.3,.72,.22],.0095));
const robeG=(bot)=>once('robe'+bot,()=>mesh((x,y,z)=>{const t=Math.min(1,Math.max(0,(y-bot)/(1-bot)));
 const r=y<1?.25-.085*Math.pow(t,.7):.165+.03*Math.sin(Math.min(1,(y-1)/.4)*2.2),a=Math.atan2(x,z),f=.014*(1-t)*Math.sin(a*11+y*2)+.004*Math.sin(a*19);
 let d=(len(x,z*1.32,0)-r-f)*.72;d=smax(d,y-1.44,.1);d=smax(d,bot-y,.02);const ax=Math.abs(x);
 d=smin(d,ell(ax,y,z,.165,1.385,-.012,.075,.062,.068),.06);d=smin(d,cap(x,y,z,[0,1.4,-.015],[0,1.5,-.02],.066,.05),.04);return d+.003*noise(x*3,y*2,z*3)},[-.33,bot-.03,-.27],[.33,1.53,.27],.0115));
const sashG=()=>once('sash',()=>mesh((x,y,z)=>{const q=len(x,z*1.25,0)-.176;let d=Math.max(Math.abs(q)-.012,Math.abs(y-1.0)-.045);d=smin(d,cap(x,y,z,[.07,1,.14],[.09,.74,.17],.02,.028),.02);return d+.003*Math.sin((y+x*.3)*190)},[-.22,.68,-.19],[.22,1.07,.22],.008));
const shoeG=()=>once('shoe',()=>mesh((x,y,z)=>smax(smin(ell(x,y,z,0,.035,.05,.045,.045,.12),ell(x,y,z,0,.05,-.03,.042,.06,.06),.03),-y,.01),[-.07,-.01,-.13],[.07,.13,.2],.006));

const eyeG=()=>once('eye',()=>{const g=new THREE.SphereGeometry(.0188,96,96),p=g.attributes.position,c=[];
 for(let i=0;i<p.count;i++){const a=Math.acos(Math.min(1,p.getZ(i)/.0188));const k=a<.2?[.01,.006,.005]:a<.47?[.1,.035,.015]:[.72,.62,.5];c.push(...k)}
 g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));return g});

export class Figure{
 constructor(o){this.o=o;const g=this.g=new THREE.Group(),S=clay(o.skin,{freq:95,bump:.16,mottle:.2,rough:.72}),C=clay(o.cloth,{freq:120,bump:.13}),C2=clay(o.cloth2||o.cloth,{freq:120,bump:.13});
  this.skin=S;const body=this.body=new THREE.Group();g.add(body);this.stand=!!o.stand;
  if(o.stand){this.robe=M(robeG(.07),C);body.add(this.robe,M(sashG(),C2));this.feet=[-1,1].map(s=>{const f=M(shoeG(),clay('#3a2013'));f.position.set(s*.09,0,.05);g.add(f);return f});this.sh=[.19,1.385,-.012];this.hy=1.61;this.al=[.3,.265];this.ar=[.062,.05,.046]}
  else{body.add(M(dhotiG(),C));this.sh=[.19,.56,-.012];this.hy=.81;this.al=[.285,.25];this.ar=[.043,.035,.026];
   if(o.sari)body.add(M(sariG(),C));else{body.add(M(seatG(),S));if(o.chadar)body.add(M(o.chadar===2?shawlG():chadarG(),C2));
    if(o.mala)for(let i=0;i<34;i++){const a=i/34*Math.PI*2,b=M(once('bead',()=>new THREE.SphereGeometry(.0062,8,8)),once('beadm',()=>clay('#6b4324')));b.position.set(Math.sin(a)*.066,.645-Math.cos(a)*.022,-.02+Math.cos(a)*.066);body.add(b)}}}
  const h=this.head=new THREE.Group();h.position.set(0,this.hy,0);body.add(h);const hm=this.hm=new THREE.Group();h.add(hm);hm.position.z=.012;if(o.child)hm.scale.set(1.13,1.08,1.1);
  hm.add(M(headG(),S));this.lips=M(lipG(),clay(o.lip||'#7a3423',{freq:150,bump:.08,rough:.6}));hm.add(this.lips);
  this.mouth=new THREE.Mesh(new THREE.SphereGeometry(1,20,14),new THREE.MeshStandardMaterial({color:'#1c0705',roughness:.9}));this.mouth.position.set(0,-.06,.081);hm.add(this.mouth);
  this.teeth=new THREE.Mesh(once('teeth',()=>mesh((x,y,z)=>Math.max(box(x,y,z+x*x*9,0,0,0,.0155,.0032,.003,.002),-(Math.abs(((x+.0155)/.0052)%1-.5)>.46?.0004:1)),[-.02,-.006,-.012],[.02,.006,.006],.0011)),new THREE.MeshStandardMaterial({color:'#e6dac2',roughness:.45}));hm.add(this.teeth);
  this.up=M(once('ul',()=>mesh((x,y,z)=>cap(Math.abs(x),y,z,[0,.0008,0],[.02,-.003,-.0085],.0046,.0026),[-.027,-.009,-.015],[.027,.008,.007],.0018)),this.lips.material);this.lo=M(once('ll',()=>mesh((x,y,z)=>cap(Math.abs(x),y,z,[0,-.0008,0],[.0185,.0035,-.008],.0052,.0026),[-.027,-.009,-.015],[.027,.009,.008],.0018)),this.lips.material);hm.add(this.up,this.lo);
  this.ring=new THREE.Group();this.ring.position.set(0,-.06,.089);hm.add(this.ring);
  const dark=clay(o.hair||'#17100c',{freq:140,bump:.4});
  const es=o.child?1.16:o.sari?1.08:1,em=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.18});
  const lid=once('lid',()=>new THREE.SphereGeometry(.0204,26,14,0,Math.PI*2,0,Math.PI/2)),lash=once('lash',()=>new THREE.TorusGeometry(.0206,.0011,6,30,Math.PI));
  this.eyes=[-1,1].map(s=>{const e=new THREE.Group();e.position.set(s*.0315,.006,.0765);e.scale.set(es*1.12,es,es);e.rotation.y=s*.16;hm.add(e);const b=new THREE.Mesh(eyeG(),em);b.receiveShadow=true;
   const u=new THREE.Group(),w=new THREE.Group();u.add(M(lid,S));w.add(M(lid,S));const l1=new THREE.Mesh(lash,dark);l1.rotation.x=Math.PI/2;u.add(l1);w.children[0].rotation.x=Math.PI;e.add(b,u,w);return{b,u,w}});
  const bg=once('brow',()=>mesh((x,y,z)=>cap(x,y-.0045*Math.cos(x*60),z,[-.018,0,0],[.019,-.002,-.006],.0044,.0024),[-.028,-.012,-.015],[.028,.014,.01],.0018));
  this.brows=[-1,1].map(s=>{const b=M(bg,dark);b.scale.x=s;if(o.child||o.sari)b.scale.y=b.scale.z=.7;hm.add(b);return b});
  if(o.hairCap)hm.add(M(hairG(),dark));if(o.shikha)hm.add(M(shikhaG(),dark));if(o.beard!=null)hm.add(M(beardG(o.beard),clay(o.beardC||'#17100c',{freq:140,bump:.4})));
  if(o.turban)hm.add(M(turbanG(),clay(o.turban,{freq:120,bump:.13})));
  if(o.sari){const hr=M(hairG(),dark);hm.add(hr);h.add(M(veilG(),C));const b=M(new THREE.SphereGeometry(.0062,14,10),clay('#a3180f'));b.scale.z=.4;b.position.set(0,.036,.0935);hm.add(b)}
  if(o.tilak)for(const s of[-1,1]){const t=M(once('tl',()=>new THREE.CapsuleGeometry(.0017,.034,4,8)),once('tlm',()=>clay('#d8c08a')));t.position.set(s*.0055,.051,.0865);t.rotation.set(-.32,0,-s*.07);hm.add(t)}
  const A=o.stand?C:S;this.arms=[-1,1].map(s=>{const sg=(a,b)=>M(new THREE.CylinderGeometry(b,a,1,18,1),A),u=sg(this.ar[0],this.ar[1]),f=sg(this.ar[1],this.ar[2]),e=M(new THREE.SphereGeometry(this.ar[1],18,14),A),sh=M(new THREE.SphereGeometry(this.ar[0],18,14),A);
   const hd=new THREE.Group(),hs={};for(const[k,c]of[['flat',.06],['rest',.32],['grip',.82]]){const m=M(handG(c),S);if(s>0)m.scale.x=-1;m.visible=false;hd.add(m);hs[k]=m}
   if(o.sari)for(const[c,z]of[['#efe6d2',-.022],['#8f1410',-.033],['#efe6d2',-.044]]){const b=M(new THREE.TorusGeometry(.031,.0042,8,26),clay(c,{rough:.4}));b.position.z=z;hd.add(b)}
   if(o.stand){const cf=M(new THREE.CylinderGeometry(.05,.053,.05,20,1,false),C2);cf.rotation.x=Math.PI/2;cf.position.z=-.028;hd.add(cf)}
   g.add(u,f,e,sh,hd);return{s,u,f,e,sh,hd,hs}});
  g.scale.setScalar(o.scale||1);this.reset()}
 reset(){this.face({});this.g.visible=true;this.lean(0,0);this.look(0,0);this.g.position.y=0;
  for(const s of[-1,1])this.stand?this.arm(s,[s*.25,.83,.06],[0,-1,.15],[-s,0,0],'rest'):this.arm(s,[s*.25,.205,.12],[s*.18,-.12,1],[0,-1,0],'rest')}
 place(x,z,ry=0){this.g.position.set(x,0,z);this.g.rotation.set(0,ry,0);this.g.updateMatrixWorld(true);return this}
 lean(x,z=0){this.body.rotation.set(x,0,z)}
 look(yaw,pitch=0,roll=0){this.head.rotation.set(pitch,yaw,roll,'YXZ')}
 lookAt(x,y,z,k=1){this.g.updateMatrixWorld(true);const p=this.body.worldToLocal(V(x,y,z)).sub(this.head.position),yw=Math.atan2(p.x,p.z),pt=-Math.atan2(p.y,Math.hypot(p.x,p.z));this.look(Math.max(-1.25,Math.min(1.25,yw))*k,Math.max(-.6,Math.min(.75,pt))*k)}
 // open: веки 0..1.4, gx/gy — взгляд, brow — подъём, frown — сведение, mouth — раскрытие, wide — растянутость
 face({open=1,gx=0,gy=0,brow=0,frown=0,sad=0,mouth=0,wide=1,smile=0}){for(const e of this.eyes){e.b.rotation.set(gy,gx,0);const a=-.62+ (1-open)*.9-gy*-.35;e.u.rotation.x=-( .62*open-.24*(1-open))+gy*.4;e.w.rotation.x=.5-.28*(1-Math.min(1,open))*1.2}
  this.brows.forEach((b,i)=>{const s=i?1:-1;b.position.set(s*(.0335-frown*.0065),.0335+brow*.0165-frown*.0085,.0905+frown*.002);b.rotation.set(-.2,s*.42,s*(-.02+frown*.52-sad*.6))});
  const o=mouth>.04,mo=Math.min(1.2,mouth),rd=this.o.child?.8:1;this.lips.visible=!o;for(const q of[this.mouth,this.up,this.lo,this.teeth])q.visible=o;this.lips.scale.set(wide*(1+smile*.18),1,1);
  if(o){const w=(.92+.1*mo)*wide*rd,g=.003+.0195*mo;this.up.position.set(0,-.0525+.0012*mo,.0915);this.up.scale.set(w,1,1);this.lo.position.set(0,-.0565-g,.0895-.004*mo);this.lo.scale.set(w*(.97-.1*mo),1,1);this.mouth.position.set(0,-.0545-g*.5,.0805);this.mouth.scale.set(.0188*w,.0025+g*.56,.0105);this.teeth.position.set(0,-.0572,.0878);this.teeth.scale.set(w*.88,Math.min(1,.35+mo*1.3),1)}}
 // запястье в точке p (мир или местные координаты), f — куда пальцы, n — куда ладонь
 arm(s,p,f,n,pose='rest',world=false){const a=this.arms[s<0?0:1],W=V(...p),F=V(...f),Nn=V(...n);this.g.updateMatrixWorld(true);
  if(world){this.g.worldToLocal(W);const q=this.g.getWorldQuaternion(new THREE.Quaternion()).invert();F.applyQuaternion(q);Nn.applyQuaternion(q)}
  const sh=V(s*this.sh[0],this.sh[1],this.sh[2]).applyEuler(this.body.rotation);let d=W.clone().sub(sh),L=d.length(),[l1,l2]=this.al;const mx=(l1+l2)*.995;if(L>mx){const k=L/mx;l1*=k;l2*=k}
  d.normalize();const ca=Math.min(1,Math.max(-1,(l1*l1+L*L-l2*l2)/(2*l1*L))),pole=V(s*.42,-.75,-.45);pole.addScaledVector(d,-pole.dot(d)).normalize();
  const el=sh.clone().addScaledVector(d,l1*ca).addScaledVector(pole,l1*Math.sqrt(1-ca*ca));
  const put=(m,p,q)=>{const v=q.clone().sub(p);m.position.copy(p).addScaledVector(v,.5);m.scale.set(1,v.length(),1);m.quaternion.setFromUnitVectors(V(0,1,0),v.normalize())};
  put(a.u,sh,el);put(a.f,el,W);a.e.position.copy(el);a.sh.position.copy(sh);
  F.normalize();const Y=Nn.clone().negate();Y.addScaledVector(F,-Y.dot(F)).normalize();const X=Y.clone().cross(F);a.hd.position.copy(W);a.hd.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,Y,F));
  for(const k in a.hs)a.hs[k].visible=k===pose}
 // ладони ложатся на торцы мриданги с боков; f — куда смотрят пальцы (мир), away — отвести руки от торцов
 gripEnds(drum,f,{away=0,up=0,pose='flat'}={}){drum.updateMatrixWorld(true);this.g.updateMatrixWorld(true);const q=drum.getWorldQuaternion(new THREE.Quaternion()),ax=V(1,0,0).applyQuaternion(q),c=drum.getWorldPosition(V(0,0,0));
  for(const e of[-1,1]){const n=ax.clone().multiplyScalar(-e),F=V(...f);F.addScaledVector(n,-F.dot(n)).normalize();
   const w=c.clone().addScaledVector(ax,e*.3).addScaledVector(F,-.055).addScaledVector(n,-(.021+away));w.y+=up;
   const s=this.g.worldToLocal(c.clone().addScaledVector(ax,e)).x<this.g.worldToLocal(c.clone()).x?-1:1;this.arm(s,w.toArray(),F.toArray(),n.toArray(),pose,true)}}
 // черепок зажат между ладонью, большим пальцем и согнутыми пальцами правой руки
 holdShard(o){this.g.updateMatrixWorld(true);const h=this.arms[0].hd;h.getWorldQuaternion(o.quaternion).multiply(new THREE.Quaternion().setFromAxisAngle(V(1,0,0),-.62));o.position.copy(h.localToWorld(V(.036,-.033,.058)));o.scale.setScalar(.85*this.g.scale.x)}
 // точка черепка, которой он стучит
 shardTip(){return this.arms[0].hd.localToWorld(V(.1,-.036,.058))}
}
