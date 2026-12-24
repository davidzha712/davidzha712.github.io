// Holiday look for the home page: tints the wave, adds one effect behind the portrait and a short greeting.
// The visitor's own date decides. Preview any look with ?fest=<id>, switch it off with ?fest=none.
const G=(en,de,zh)=>({en,de,zh}),rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);
export const LOOKS={
  newyear:{fx:'fire',c:['#ffd27a','#ffffff','#8fb8ff'],tint:['#ffcf78','#7f9dff'],say:G('Happy New Year','Frohes neues Jahr','新年快乐')},
  women:{fx:'petal',c:['#ff9ec4','#ffd0e0','#e77fb0'],tint:['#ffb3d1','#c79bff'],say:G("Happy International Women's Day",'Alles Gute zum Frauentag','国际妇女节快乐')},
  labour:{fx:'petal',c:['#ffffff','#d8f0c8','#ffd9e6'],tint:['#d4f2bd','#ffd9e6'],say:G('Happy Labour Day','Schönen Tag der Arbeit','劳动节快乐')},
  easter:{fx:'petal',c:['#fff3b0','#ffc9de','#d5f0c1'],tint:['#ffe58a','#a9e6a0'],say:G('Happy Easter','Frohe Ostern','复活节快乐')},
  unity:{fx:'fire',c:['#ffcc3d','#ff4a3a','#fff1c9'],tint:['#ffc83d','#e2382c'],say:G('Happy German Unity Day','Schönen Tag der Deutschen Einheit','德国统一日快乐')},
  advent:{fx:'snow',c:['#ffffff','#ffe2b0','#cfe0ff'],tint:['#ffdca0','#9fb9ee'],say:G('Happy Advent season','Schöne Adventszeit','降临节快乐')},
  christmas:{fx:'snow',c:['#ffffff','#ffd792','#d8e6ff'],tint:['#ffd38a','#4fae7c'],say:G('Merry Christmas','Frohe Weihnachten','圣诞快乐')},
  spring:{fx:'lantern',c:['#ff3b26','#ffc24d','#ff7a3c'],tint:['#ff4a33','#ffbe4a'],say:G('Happy Chinese New Year','Frohes chinesisches Neujahrsfest','春节快乐')},
  lantern:{fx:'lantern',c:['#ff8a2b','#ffd873','#ff4a2e'],tint:['#ff9a3d','#ff5a3c'],say:G('Happy Lantern Festival','Schönes Laternenfest','元宵节快乐')},
  dragon:{fx:'leaf',c:['#7fd18b','#c5eba0','#4fa88a'],tint:['#8fe0a0','#3fa7a0'],say:G('Happy Dragon Boat Festival','Schönes Drachenbootfest','端午安康')},
  qixi:{fx:'star',c:['#cfd6ff','#ffc4e6','#9fb4ff'],tint:['#a9b6ff','#ff9fd6'],say:G('Happy Qixi Festival','Schönes Qixi-Fest','七夕快乐')},
  moon:{fx:'lantern',moon:1,c:['#ffb347','#ffe6a3','#ff8f3a'],tint:['#ffd98a','#7f93d9'],say:G('Happy Mid-Autumn Festival','Schönes Mondfest','中秋快乐')},
  china:{fx:'fire',c:['#ff4a33','#ffcf4d','#ffe9b8'],tint:['#ff4a33','#ffc24d'],say:G("Happy China's National Day",'Schönen Nationalfeiertag Chinas','国庆节快乐')},
};
// Spring Festival, Lantern, Dragon Boat, Qixi and Mid-Autumn as month+day, from the Hong Kong Observatory calendar tables.
// Not from Intl's Chinese calendar: it puts the 2027 Spring Festival one day late.
// shortcut: the table ends in 2040, then only the fixed dates and Easter are left; extend it from hko.gov.hk.
const LUNAR={2026:'0217 0303 0619 0819 0925',2027:'0206 0220 0609 0808 0915',2028:'0126 0209 0528 0826 1003',2029:'0213 0227 0616 0816 0922',2030:'0203 0217 0605 0805 0912',2031:'0123 0206 0624 0824 1001',2032:'0211 0225 0612 0812 0919',2033:'0131 0214 0601 0801 0908',2034:'0219 0305 0620 0820 0927',2035:'0208 0222 0610 0810 0916',2036:'0128 0211 0530 0828 1004',2037:'0215 0301 0618 0817 0924',2038:'0204 0218 0607 0807 0913',2039:'0124 0207 0527 0826 1002',2040:'0212 0226 0614 0814 0920'};
const easter=y=>{const a=y%19,b=y/100|0,c=y%100,h=(19*a+b-(b>>2)-((b-((b+8)/25|0)+1)/3|0)+15)%30,l=(32+2*(b%4)+2*(c>>2)-h-c%4)%7,m=(a+11*h+22*l)/451|0,n=h+l-7*m+114;return new Date(y,(n/31|0)-1,n%31+1,12)};
/** Holiday id for a local date, or undefined. */
export function pick(now){
  const y=now.getFullYear(),at=(m,d)=>new Date(y,m-1,d,12),day=at(now.getMonth()+1,now.getDate()),add=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+n,12);
  const md=(day.getMonth()+1)*100+day.getDate(),moon=(LUNAR[y]||'').split(' ').map(Number);
  if(moon[0]){const f=at(moon[0]/100|0,moon[0]%100);if(day>=add(f,-1)&&day<=add(f,6))return'spring'}
  const l=['lantern','dragon','qixi','moon'][moon.indexOf(md,1)-1];if(l)return l;
  if(md>=1231||md<=102)return'newyear';
  if(md>=1224&&md<=1226)return'christmas';
  const e=easter(y);if(day>=e&&day<=add(e,1))return'easter';
  const x=at(12,24);if(day>=add(x,-x.getDay()-21)&&day<x)return'advent';
  return{308:'women',501:'labour',1001:'china',1002:'china',1003:'unity'}[md];
}

const FX={snow:[0,1500],petal:[1,150],leaf:[2,130],fire:[3,16000],lantern:[4,700],star:[5,5000]};
function start(look){
  const root=document.documentElement,hero=document.getElementById('top'),calm=matchMedia('(prefers-reduced-motion: reduce)');
  window.festHot=rgb(look.c[look.fx==='snow'?1:0]);
  const css=document.createElement('style');css.textContent=`
.f-tint,.f-moon,.f-fx{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.f-tint{mix-blend-mode:multiply;background:linear-gradient(100deg,${look.tint[1]},${look.tint[0]} 48%,${look.tint[1]})}
.f-moon{inset:9svh 13vw auto auto;width:min(46vw,58svh);height:auto;aspect-ratio:1;border-radius:50%;background:radial-gradient(ellipse 26% 20% at 32% 36%,rgb(160 128 78/.3),transparent),radial-gradient(ellipse 20% 28% at 60% 64%,rgb(160 128 78/.22),transparent),radial-gradient(ellipse 24% 15% at 60% 26%,rgb(160 128 78/.2),transparent),radial-gradient(circle at 45% 42%,#fff6dc,#f6dda0 62%,#d9ae62);box-shadow:0 0 90px 24px rgb(255 214 130/.38),0 0 260px 90px rgb(255 196 100/.2)}
.f-say{position:absolute;left:0;bottom:calc(100% + 16px);margin:0;padding:8px 16px;border-radius:99px;border:1px solid rgb(255 255 255/.22);background:rgb(14 14 14/.74);color:${look.c[1]};font-size:15px;font-weight:550;line-height:1.3;white-space:nowrap}
@media (max-width:820px),(max-aspect-ratio:1/1){.f-moon{inset:11svh auto auto 50%;translate:-50% 0;width:74vw}}`;
  document.head.append(css);
  const el=(tag,c)=>{const n=document.createElement(tag);n.className=c;n.ariaHidden='true';return n};
  document.querySelectorAll('.hero video,.end video').forEach(v=>v.after(el('i','f-tint')));
  const man=hero.querySelector('.man');if(look.moon)man.before(el('i','f-moon'));
  const say=document.createElement('p');say.className='f-say';say.textContent=look.say[root.lang.slice(0,2)]||look.say.en;hero.querySelector('.copy').prepend(say);

  const cv=el('canvas','f-fx'),gl=cv.getContext('webgl2',{antialias:false,powerPreference:'low-power'});if(!gl)return;
  const vs=`#version 300 es
precision highp float;uniform float t,asp,px;uniform int mode;uniform vec3 pal[3];out vec4 c;out vec2 spin;flat out int kind;
float H(uint i){uint x=i*747796405u+2891336453u;x=((x>>((x>>28u)+4u))^x)*277803737u;x=(x>>22u)^x;return float(x)/4294967295.;}
vec4 R(int i){uint n=uint(i)*4u;return vec4(H(n),H(n+1u),H(n+2u),H(n+3u));}
void main(){
  vec4 r=R(gl_VertexID),q=R(gl_VertexID+50000);vec2 p;float size,a;vec3 col=pal[int(q.x*2.99)];kind=0;spin=vec2(1.,0.);
  if(mode==0){float z=pow(r.x,5.),u=fract(r.y+t*mix(.028,.12,z));p=vec2(r.z*2.2-1.1+.035*sin(t*.6+r.w*40.)+.05*(u-.5),1.08-u*2.16);size=mix(1.7,17.,z)+r.w;a=mix(.85,.2,sqrt(z));col=mix(pal[0],col,step(.7,q.y));}
  else if(mode<3){float z=r.x,u=fract(r.y+t*mix(.022,.05,z)),b=t*(.5+q.y)+q.z*6.3;p=vec2(fract(r.z+u*.28+.02*sin(b))*2.3-1.15,1.12-u*2.24);size=mix(9.,34.,z*z);a=mix(.5,.92,z);kind=mode;spin=vec2(cos(b),sin(b*.7));}
  else if(mode==3){const float K=6.,P=6.6;float s=floor(r.x*K),w=t/P+s/K,n=floor(w),u=fract(w);vec4 o=R(int(s*31.+n*197.)+90000);
    vec2 at=vec2(mix(-.35,.92,o.x),mix(.2,.82,o.y));float lag=q.w*q.w*.05;
    if(u<.17){float v=max(0.,u/.17-q.w*.16);p=vec2(at.x+.008*(q.y-.5),mix(-1.,at.y,1.-pow(1.-v,2.)));size=2.6;a=.8*step(.9,r.y)*(1.-q.w);col=pal[1];}
    else{float v=max(0.,(u-.17)/.83-lag),g=r.y*6.2832,k=r.z*2.-1.,m=sqrt(1.-k*k)*mix(.9,1.,r.w)*(q.z<.3?.35+.6*q.y:1.);vec2 d=vec2(cos(g),sin(g))*m;float reach=mix(.42,.72,o.z)*(1.-exp(-5.5*v));
      p=at+vec2(d.x/asp,d.y)*reach;p.y-=.34*v*v;size=mix(4.6,1.9,v);a=1.25*pow(1.-v,1.05)*mix(.12,1.,smoothstep(0.,.13,v))*step(1e-4,v)*(1.-q.w*.45)*mix(1.,.6+.4*sin(t*11.+r.w*60.),v);col=mix(pal[int(o.w*2.99)],pal[2],pow(1.-v,9.));}}
  else if(mode==4){bool big=gl_VertexID<34;float z=big?pow(r.x,1.6):r.x,u=fract(r.y+t*(big?mix(.012,.03,z):mix(.02,.06,z)));
    p=vec2(r.z*2.16-1.08+.03*sin(t*.35+r.w*30.),u*2.3-1.15);
    if(big){size=mix(32.,150.,z);a=mix(.5,1.,z);kind=3;spin=vec2(.07*sin(t*.8+r.w*20.),z);col=q.x<.72?pal[0]:pal[2];}
    else{size=mix(1.4,4.,z*z);a=.3+.6*z*(.6+.4*sin(t*2.+r.w*50.));col=pal[1];}
    a*=smoothstep(0.,.16,u)*smoothstep(1.,.84,u);}
  else{float x=r.x*2.2-1.1,g=(q.y+q.z+q.w-1.5)*.62;bool far=r.w>.72;p=vec2(x+.012*sin(t*.1+r.y*6.),far?r.y*2.-1.:.34+x*.34+g*g*g*3.+g*.22);size=1.+3.4*pow(r.z,14.)+r.y;a=(.3+.7*r.z)*(.62+.38*sin(t*(.6+q.x*1.8)+r.y*50.));}
  gl_Position=vec4(p,0.,1.);gl_PointSize=size*px;c=vec4(col,a);
}`,fs=`#version 300 es
precision highp float;in vec4 c;in vec2 spin;flat in int kind;out vec4 o;
void main(){vec2 p=gl_PointCoord*2.-1.;
  if(kind==0){float a=smoothstep(1.,.15,length(p))*c.a;o=vec4(c.rgb*a,a);return;}
  if(kind<3){float g=spin.y*3.14,s=sin(g),k=cos(g);p=mat2(k,s,-s,k)*p;p.y/=.35+.65*abs(spin.x);
    float w=kind==1?.62*sqrt(max(0.,1.-p.x*p.x))*(1.-.35*p.x):.24*(1.-p.x*p.x),d=w-abs(p.y),a=smoothstep(0.,.1,d)*c.a;
    vec3 l=c.rgb*(.62+.38*abs(spin.x))*(kind==1?.8+.25*p.x:.75+.5*smoothstep(.05,.0,abs(p.y)));o=vec4(l*a,a);return;}
  p.x+=p.y*spin.x;p*=1.75;float e=pow(abs(p.x)/.78,2.5)+pow(abs(p.y)/.64,2.5),body=smoothstep(1.04,.94,e);
  float cap=smoothstep(.03,.0,abs(p.x)-.34)*smoothstep(.03,.0,abs(abs(p.y)-.68)-.05),tas=smoothstep(.05,.0,abs(p.x)-.05)*step(.72,p.y)*smoothstep(1.25,.9,p.y);
  float rib=.84+.16*cos(p.x/sqrt(max(.05,1.-p.y*p.y*.9))*15.),lit=exp(-dot(p-vec2(0.,.16),p-vec2(0.,.16))*2.6);
  vec3 l=c.rgb*(.42+.35*rib)+vec3(1.,.72,.32)*lit*.75;float glow=.34*exp(-dot(p,p)*1.35)*smoothstep(1.75,1.1,length(p));
  vec3 gold=vec3(1.,.76,.32);float hard=max(cap,tas);vec3 rgb=mix(l,gold*.9,hard);float a=max(body,hard);
  o=vec4(rgb*a+c.rgb*glow*(1.-a),a+glow*(1.-a))*c.a;}`;
  const pr=gl.createProgram();
  for(const[k,src]of[[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){const s=gl.createShader(k);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)&&!gl.isContextLost())console.error(gl.getShaderInfoLog(s));gl.attachShader(pr,s)}
  gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return;
  gl.useProgram(pr);man.before(cv);
  const U=k=>gl.getUniformLocation(pr,k),ut=U('t'),ua=U('asp'),up=U('px'),[mode,full]=FX[look.fx],small=innerWidth<820,n=small&&look.fx!=='lantern'?full*.55|0:full;
  gl.uniform1i(U('mode'),mode);gl.uniform3fv(U('pal'),look.c.flatMap(rgb));
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,look.fx==='fire'||look.fx==='star'?gl.ONE:gl.ONE_MINUS_SRC_ALPHA);
  let t=23,last=0,raf=0,on=false;
  const draw=()=>{gl.clear(gl.COLOR_BUFFER_BIT);gl.uniform1f(ut,t);gl.drawArrays(gl.POINTS,0,n)};
  const run=()=>on&&!calm.matches&&!document.body.classList.contains('paused');
  const loop=now=>{t+=Math.min(.05,(now-last)/1000);last=now;draw();raf=run()?requestAnimationFrame(loop):0};
  const wake=()=>{if(!raf&&run()){last=performance.now();raf=requestAnimationFrame(loop)}};
  new ResizeObserver(()=>{const d=Math.min(devicePixelRatio||1,1.75);cv.width=cv.clientWidth*d;cv.height=cv.clientHeight*d;gl.viewport(0,0,cv.width,cv.height);gl.uniform1f(ua,cv.width/cv.height);gl.uniform1f(up,d*(small?.72:Math.max(1,cv.clientHeight/900)));draw()}).observe(cv);
  new IntersectionObserver(([e])=>{on=e.isIntersecting;wake()}).observe(hero);
  new MutationObserver(wake).observe(document.body,{attributeFilter:['class']});calm.addEventListener('change',wake);
  cv.addEventListener('webglcontextlost',()=>cv.remove());
}
if(typeof document!=='undefined'){const q=new URLSearchParams(location.search).get('fest')??pick(new Date());if(Object.hasOwn(LOOKS,q??''))start(LOOKS[q])}
