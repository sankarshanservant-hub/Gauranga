// Лепка: формы задаются «мягкими» функциями расстояния и превращаются в сетку (surface nets).
import * as THREE from 'three';
export const len=(x,y,z)=>Math.sqrt(x*x+y*y+z*z);
export const smin=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25};
export const smax=(a,b,k)=>-smin(-a,-b,k);
export const ell=(x,y,z,cx,cy,cz,rx,ry,rz)=>{x-=cx;y-=cy;z-=cz;const k0=len(x/rx,y/ry,z/rz),k1=len(x/rx/rx,y/ry/ry,z/rz/rz);return k1<1e-6?-Math.min(rx,ry,rz):k0*(k0-1)/k1};
export const cap=(x,y,z,a,b,r1,r2=r1)=>{const bx=b[0]-a[0],by=b[1]-a[1],bz=b[2]-a[2],px=x-a[0],py=y-a[1],pz=z-a[2];
 const h=Math.min(1,Math.max(0,(px*bx+py*by+pz*bz)/(bx*bx+by*by+bz*bz)));return len(px-bx*h,py-by*h,pz-bz*h)-(r1+(r2-r1)*h)};
export const box=(x,y,z,cx,cy,cz,hx,hy,hz,r)=>{x=Math.abs(x-cx)-hx+r;y=Math.abs(y-cy)-hy+r;z=Math.abs(z-cz)-hz+r;
 return len(Math.max(x,0),Math.max(y,0),Math.max(z,0))+Math.min(Math.max(x,y,z),0)-r};
export function mesh(f,lo,hi,step){
 const n=[0,1,2].map(i=>Math.ceil((hi[i]-lo[i])/step)+1),[nx,ny,nz]=n,v=new Float32Array(nx*ny*nz),id=(i,j,k)=>i+nx*(j+ny*k);
 for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)v[id(i,j,k)]=f(lo[0]+i*step,lo[1]+j*step,lo[2]+k*step);
 const vi=new Int32Array(nx*ny*nz).fill(-1),pos=[],idx=[];
 for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){
  let m=0,c=[];for(let q=0;q<8;q++){const a=v[id(i+(q&1),j+(q>>1&1),k+(q>>2))];c.push(a);if(a<0)m|=1<<q}
  if(m===0||m===255)continue;let sx=0,sy=0,sz=0,e=0;
  for(let q=0;q<8;q++)for(const b of[1,2,4]){if(q&b)continue;const r=q|b;if((c[q]<0)===(c[r]<0))continue;const t=c[q]/(c[q]-c[r]);
   sx+=(q&1)+(b===1?t:0);sy+=(q>>1&1)+(b===2?t:0);sz+=(q>>2)+(b===4?t:0);e++}
  vi[id(i,j,k)]=pos.length/3;pos.push(lo[0]+(i+sx/e)*step,lo[1]+(j+sy/e)*step,lo[2]+(k+sz/e)*step)}
 const quad=(a,b,c,d,fl)=>{if(a<0||b<0||c<0||d<0)return;fl?idx.push(a,c,b,a,d,c):idx.push(a,b,c,a,c,d)};
 for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const s=v[id(i,j,k)]<0;
  if(s!==(v[id(i+1,j,k)]<0))quad(vi[id(i,j-1,k-1)],vi[id(i,j,k-1)],vi[id(i,j,k)],vi[id(i,j-1,k)],!s);
  if(s!==(v[id(i,j+1,k)]<0))quad(vi[id(i-1,j,k-1)],vi[id(i-1,j,k)],vi[id(i,j,k)],vi[id(i,j,k-1)],!s);
  if(s!==(v[id(i,j,k+1)]<0))quad(vi[id(i-1,j-1,k)],vi[id(i,j-1,k)],vi[id(i,j,k)],vi[id(i-1,j,k)],!s)}
 const g=new THREE.BufferGeometry(),nr=new Float32Array(pos.length),h=step*.6;
 for(let i=0;i<pos.length;i+=3){const[x,y,z]=[pos[i],pos[i+1],pos[i+2]];let a=f(x+h,y,z)-f(x-h,y,z),b=f(x,y+h,z)-f(x,y-h,z),c=f(x,y,z+h)-f(x,y,z-h);const l=len(a,b,c)||1;nr[i]=a/l;nr[i+1]=b/l;nr[i+2]=c/l}
 g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nr,3));g.setIndex(idx);return g}
// Глиняная поверхность: пятна и следы пальцев без текстур
const N=`varying vec3 vO;float hh(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float nz(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
export function clay(color,{freq=60,bump=.35,mottle=.22,rough=.82,...o}={}){
 const m=new THREE.MeshStandardMaterial({color,roughness:rough,...o});
 m.onBeforeCompile=s=>{s.uniforms.uF={value:freq};s.uniforms.uB={value:bump};s.uniforms.uM={value:mottle};
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vO;').replace('#include <begin_vertex>','#include <begin_vertex>\nvO=position;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uF,uB,uM;'+N)
   .replace('#include <color_fragment>','#include <color_fragment>\nfloat q0=nz(vO*uF);diffuseColor.rgb*=1.-uM*.5+uM*(.6*nz(vO*uF*.23)+.4*q0);')
   .replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\n{vec3 p=vO*uF;vec3 gr=vec3(nz(p+vec3(.2,0,0))-q0,nz(p+vec3(0,.2,0))-q0,nz(p+vec3(0,0,.2))-q0);normal=normalize(normal-uB*(mat3(viewMatrix)*gr)*3.);}')};
 m.customProgramCacheKey=()=>'clay';return m}
