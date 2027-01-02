// Дом, улица, мриданга, черепки, лампа, факелы.
import * as THREE from 'three';
import {mesh,clay,smin,smax,ell,cap,box,len} from './sdf.js';
import {PR} from './profile.js';
let sd=7;export const rnd=()=>((sd=(sd*16807)%2147483647)/2147483647);
const M=(g,m,x=0,y=0,z=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
const rough=(g,a,f=3)=>{const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),n=Math.sin(x*f+y*2.1)*Math.sin(y*f*1.3+z*f)*a;p.setXYZ(i,x+n*(Math.abs(g.parameters.width||1)<.5?1:.2),y,z+n)}g.computeVertexNormals();return g};
const wall=(w,h,d,x,y,z,m)=>M(rough(new THREE.BoxGeometry(w,h,d,Math.ceil(w*7),Math.ceil(h*7),Math.ceil(d*7)),.018),m,x,y,z);
const HL=.29;
export function mridanga(){const g=new THREE.Group(),pts=[];for(let i=0;i<=40;i++){const t=i/20-1;pts.push(new THREE.Vector2(PR(t),t*HL))}
 const b=M(new THREE.LatheGeometry(pts,56),clay('#a04e28',{freq:70,bump:.3}));b.rotation.z=-Math.PI/2;g.add(b);
 const strap=clay('#c9a877',{freq:90});for(let i=0;i<22;i++){const a=i/22*Math.PI*2,c=[];for(let k=0;k<=10;k++){const t=k/5-1,r=PR(t)+.003,q=a+(i%2?1:-1)*.07*t;c.push(new THREE.Vector3(t*HL,Math.cos(q)*r,Math.sin(q)*r))}g.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(c),16,.0024,5),strap))}
 for(const s of[-1,1]){const r=PR(s),k=new THREE.Group();const rim=M(new THREE.TorusGeometry(r+.002,.0095,10,48),clay('#b18d5b'));const sk=M(new THREE.CylinderGeometry(r,r,.008,48),clay('#dcc59c',{freq:50,bump:.12,mottle:.3}));sk.rotation.x=Math.PI/2;const sp=M(new THREE.CylinderGeometry(r*(s<0?.66:.42),r*(s<0?.68:.44),.011,40),clay('#15110f',{rough:.5,bump:.1}));sp.rotation.x=Math.PI/2;k.add(rim,sk,sp);k.rotation.y=Math.PI/2;k.position.x=s*HL;g.add(k)}
 return g}
function shard(t0,t1,a0,a1){const N=7,P=[],I=[],th=.011,j=[0,1,2,3].map(()=>[...Array(N+1)].map((_,i)=>(i===0||i===N)?0:(rnd()-.5)*.16));
 for(const s of[0,1])for(let i=0;i<=N;i++)for(let k=0;k<=N;k++){let u=i/N,v=k/N;const uu=u+(1-u)*j[0][k]+u*j[1][k],vv=v+(1-v)*j[2][i]+v*j[3][i];const t=t0+(t1-t0)*uu,a=a0+(a1-a0)*vv,r=PR(t)-s*th;P.push(t*HL,Math.cos(a)*r,Math.sin(a)*r)}
 const q=(N+1)*(N+1),id=(s,i,k)=>s*q+i*(N+1)+k;for(let i=0;i<N;i++)for(let k=0;k<N;k++){const a=id(0,i,k),b=id(0,i+1,k),c=id(0,i+1,k+1),d=id(0,i,k+1);I.push(a,c,b,a,d,c);I.push(a+q,b+q,c+q,a+q,c+q,d+q)}
 const e=(a,b)=>I.push(a,b,b+q,a,b+q,a+q);for(let i=0;i<N;i++){e(id(0,i,0),id(0,i+1,0));e(id(0,i+1,N),id(0,i,N));e(id(0,N,i),id(0,N,i+1));e(id(0,0,i+1),id(0,0,i))}
 let g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g=g.toNonIndexed();g.computeVertexNormals();g.center();return g}
export function shards(){const g=new THREE.Group(),m=clay('#a8532b',{freq:70,bump:.3,side:THREE.DoubleSide}),L=[];
 for(let i=0;i<4;i++)for(let k=0;k<5;k++){const o=M(shard(-.95+i*.475,-.95+(i+1)*.475,k*1.257,(k+1)*1.257),m);o.userData={x:(i-1.5)*.17+(rnd()-.5)*.2,z:(rnd()-.25)*.62,y:.03+rnd()*.025,r:[rnd()*6,rnd()*6,(rnd()-.5)*.9],w:5+rnd()*6,a:.25+rnd()*.5};g.add(o);L.push(o)}
 const sk=clay('#dcc59c',{side:THREE.DoubleSide}),st=clay('#c9a877');for(const s of[-1,1]){const d=new THREE.Group(),r=PR(s);const c=M(new THREE.CylinderGeometry(r,r,.008,40),sk),t=M(new THREE.TorusGeometry(r,.009,8,40),clay('#b18d5b')),b=M(new THREE.CylinderGeometry(r*.48,r*.5,.011,30),clay('#15110f'));t.rotation.x=Math.PI/2;d.add(c,t,b);
  for(let i=0;i<7;i++){const a=i*.9,q=new THREE.CatmullRomCurve3([0,1,2,3].map(k=>new THREE.Vector3(Math.cos(a+k*.25)*(r+k*.06),-.0+.015*Math.sin(k*2+i),Math.sin(a+k*.25)*(r+k*.06))));d.add(M(new THREE.TubeGeometry(q,12,.0023,5),st))}
  d.userData={x:s*.3,z:.12+s*.1,y:.035,r:[.1*s,0,.14],w:7,a:.3};g.add(d);L.push(d)}
 return{g,L}}
export const heroShard=()=>M(shard(-.1,.42,0,1.25),clay('#a8532b',{freq:70,bump:.3,side:THREE.DoubleSide}));
export function flame(s=1){const g=new THREE.Group(),mk=(c,r,h,o)=>{const q=new THREE.Mesh(new THREE.SphereGeometry(1,18,18),new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));const p=q.geometry.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i);if(y>0){const k=Math.pow(1-y,.75);p.setX(i,p.getX(i)*(k*.6+.4*Math.sqrt(1-y*y)));p.setZ(i,p.getZ(i)*(k*.6+.4*Math.sqrt(1-y*y)))}}q.scale.set(r*s,h*s,r*s);q.position.y=h*.55*s;return q};
 g.add(mk('#ff5a10',.034,.085,.55),mk('#ff9a30',.022,.06,.8),mk('#ffe9a8',.011,.035,1));
 const cv=document.createElement('canvas');cv.width=cv.height=128;const x=cv.getContext('2d'),q=x.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,150,60,.55)');q.addColorStop(.3,'rgba(255,110,30,.16)');q.addColorStop(1,'rgba(255,90,20,0)');x.fillStyle=q;x.fillRect(0,0,128,128);
 const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(cv),blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));sp.scale.setScalar(.75*s);sp.position.y=.04*s;g.add(sp);g.userData.sp=sp;return g}
export function lamp(){const g=new THREE.Group();g.add(M(mesh((x,y,z)=>{let d=smax(ell(x,y,z,0,.075,0,.075,.045,.075),-ell(x,y,z,0,.1,0,.062,.045,.062),.006);d=smax(d,y-.088,.004);d=smin(d,smax(cap(x,y,z,[0,.08,.06],[0,.088,.1],.018,.011),-cap(x,y,z,[0,.1,.05],[0,.102,.11],.011,.007),.004),.012);
  return smin(d,smin(cap(x,y,z,[0,.008,0],[0,.05,0],.03,.016),Math.max(len(x,z,0)-.055,Math.abs(y-.008)-.008),.015),.015)},[-.1,-.01,-.1],[.1,.12,.13],.0042),clay('#9a4c2a',{freq:80})));
 const oil=M(new THREE.CircleGeometry(.058,30),new THREE.MeshStandardMaterial({color:'#5a3a10',roughness:.15}),0,.074,0);oil.rotation.x=-Math.PI/2;g.add(oil);const f=flame(.62);f.position.set(0,.094,.095);g.add(f);g.userData.f=f;return g}
export function torch(){const g=new THREE.Group();g.add(M(new THREE.CylinderGeometry(.018,.014,.8,12),clay('#4a2f1a')),M(new THREE.CylinderGeometry(.04,.028,.14,14),clay('#1f1410'),0,.42,0));const f=flame(2.6);f.position.y=.47;g.add(f);g.userData.f=f;return g}
const thatch=(w,l)=>{const g=new THREE.Group(),m=clay('#7d6540',{freq:26,bump:1,mottle:.6});for(let i=0;i<Math.round(l*26);i++)for(let k=0;k<3;k++){const o=M(new THREE.CylinderGeometry(.018,.03,w*.5,5),m,(k-1)*w*.3+(rnd()-.5)*.06,-(k-1)*w*.13+.02*rnd(),-l/2+i/26+rnd()*.02);o.rotation.z=1.15+rnd()*.06;o.castShadow=k===2&&i%3===0;g.add(o)}return g};
const pot=()=>{const p=[[0,0],[.07,0],[.13,.06],[.15,.13],[.12,.2],[.065,.235],[.06,.25],[.085,.27]].map(a=>new THREE.Vector2(...a));return new THREE.LatheGeometry(new THREE.SplineCurve(p).getPoints(26),30)};
// стена прячется, когда камера оказалась за ней (тень остаётся)
const side=(o,a,v,k)=>{(o.isMesh?[o]:o.children).forEach(m=>m.userData.cut=[a,v,k]);return o};
export function cutaway(g,cam,on){g.traverse(m=>{const c=m.userData.cut;if(!c)return;const h=on&&(cam.position[c[0]]-c[1])*c[2]>0;if(h===!!m.userData.hid)return;m.userData.hid=h;m.userData.mat??=m.material;m.material=h?GHOST:m.userData.mat})}
const GHOST=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false});
export function room(){const g=new THREE.Group(),W=clay('#8a5d3c',{freq:9,bump:.55,mottle:.42}),F=clay('#6d4629',{freq:11,bump:.5,mottle:.4}),B=clay('#5a3d22',{freq:30,bump:.5});
 g.add(wall(5.4,.1,5.4,0,-.05,0,F),...[wall(2.15,2.7,.24,-1.63,1.35,-2.5,W),wall(2.15,2.7,.24,1.63,1.35,-2.5,W),wall(1.3,.62,.24,0,2.42,-2.5,W)].map(o=>side(o,'z',-2.4,-1)),side(wall(.2,2.7,5.2,-2.6,1.35,0,W),'x',-2.5,-1),side(wall(.2,2.7,5.2,2.6,1.35,0,W),'x',2.5,1),side(wall(5.4,2.7,.2,0,1.35,2.65,W),'z',2.55,1));const dn=g.children.length;
 g.add(M(new THREE.BoxGeometry(1.16,.1,.26),B,0,.05,-2.5));for(const s of[-1,1])g.add(M(new THREE.BoxGeometry(.09,2.12,.27),B,s*.56,1.06,-2.5));g.add(M(new THREE.BoxGeometry(1.24,.1,.27),B,0,2.13,-2.5));
 g.children.slice(dn).forEach(o=>side(o,'z',-2.4,-1));for(let i=0;i<8;i++){const b=M(new THREE.CylinderGeometry(.045,.05,5.2,10),B,-2.3+i*.66,2.68,0);b.rotation.x=Math.PI/2;g.add(side(b,'y',2.6,1))}g.add(side(M(new THREE.BoxGeometry(5.4,.06,5.4),clay('#4a3820',{freq:30,bump:.8}),0,2.76,0),'y',2.6,1));
 // простой белый узор-альпана у порога и на стене
 const al=clay('#d9cdb4',{freq:40,mottle:.5});for(let i=0;i<9;i++)for(const s of[-1,1]){const p=M(new THREE.SphereGeometry(.03,10,6),al,s*.72,.35+i*.19,-2.375);p.scale.set(.75,1.5,.1);p.rotation.z=s*(i%2?.5:-.5);g.add(side(p,'z',-2.4,-1))}
 const mat=clay('#a98a55',{freq:60,bump:.7,mottle:.4});for(const[x,z,r]of[[-.9,.55,.05],[.62,.5,-.08],[0,1.3,0],[-1.35,-.35,.3],[1.35,-.25,-.3]]){const m=M(rough(new THREE.BoxGeometry(1,.012,.9,6,1,6),.002),mat,x,.006,z);m.rotation.y=r;g.add(m)}
 const pg=pot();for(const[x,z,s]of[[-2.1,-1.95,1.3],[-1.75,-2.12,.9],[2.1,-2,1.2],[2.18,1.9,1.4],[-2.2,1.8,1.2]]){const p=M(pg,clay('#8c4526',{side:THREE.DoubleSide}),x,0,z);p.scale.setScalar(s);g.add(p)}
 return g}
export function street(){const g=new THREE.Group(),W=clay('#7d5a40',{freq:8,bump:.55,mottle:.4}),F=clay('#5c4630',{freq:9,bump:.6,mottle:.5}),D=clay('#15100d'),B=clay('#4a3422');
 g.add(wall(9,.1,26,0,-.05,-6,F));
 for(let i=0;i<5;i++)for(const s of[-1,1]){const z=2-i*4.1+(s>0?1.2:0),x=s*(1.95+.25*Math.sin(i*2.3+s)),h=2.05+.25*Math.sin(i*1.7+s*2);const d0=g.children.length;g.add(wall(.4,h,3.4,x,h/2,z,W));const t=thatch(1.5,3.9);t.position.set(x+s*.25,h+.14,z);if(s<0)t.scale.x=1;else t.rotation.y=Math.PI;t.rotation.z=0;g.add(t);
  g.add(M(new THREE.BoxGeometry(.05,.62,.5),D,x-s*.19,1.3,z+.7),M(new THREE.BoxGeometry(.07,.07,.64),B,x-s*.2,1.65,z+.7),M(new THREE.BoxGeometry(.06,1.7,.78),D,x-s*.185,.85,z-.75),M(new THREE.BoxGeometry(.08,.09,.95),B,x-s*.2,1.74,z-.75));g.children.slice(d0).forEach(o=>side(o,'x',s*1.55,s))}
 const lf=clay('#2c3a22',{freq:20,side:THREE.DoubleSide});for(const[x,z,s]of[[-1.75,-.4,1],[1.7,-4.1,1.15],[-1.6,-8.2,1.2],[2.3,-16,2],[-2,-17,2.2]]){const p=new THREE.Group();p.add(M(new THREE.CylinderGeometry(.06,.09,1.5,12),clay('#5b6138'),0,.75,0));for(let i=0;i<8;i++){const a=i*2.4,l=new THREE.PlaneGeometry(.34,1.5,4,12),q=l.attributes.position;for(let k=0;k<q.count;k++){const y=q.getY(k)+.75,x=q.getX(k)*Math.sin(Math.min(1,y/1.5*1.05+.06)*Math.PI);q.setXYZ(k,x,y*(1-.28*y),y*y*.5-Math.abs(x)*.5)}l.computeVertexNormals();const m=M(l,lf,0,1.45,0);m.rotation.set(.25+.1*(i%3),a,0,'YXZ');p.add(m)}p.position.set(x,0,z);p.scale.setScalar(s);g.add(p)}
 return g}
