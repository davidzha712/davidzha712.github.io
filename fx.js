// Particle stage: one cloud that becomes a data stream, a GPU cluster, a warehouse and an application as the page scrolls.
const stage=document.getElementById('stage'),cv=stage.querySelector('canvas'),still=matchMedia('(prefers-reduced-motion: reduce)');
const gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});
if(gl)start();else cv.remove();

function shapes(n){
  const R=Math.random,rr=(a,b)=>a+R()*(b-a),pick=a=>a[R()*a.length|0];
  const A=[0,1,2,3].map(()=>new Float32Array(n*3)),D=[0,1].map(()=>new Float32Array(n*3)),rnd=new Float32Array(n*4);
  const put=(a,i,x,y,z)=>{a[i*3]=x;a[i*3+1]=y;a[i*3+2]=z};
  const edge=(h)=>{const p=[rr(-h,h),rr(-h,h),rr(-h,h)],k=R()*3|0;for(let j=0;j<3;j++)if(j!==k)p[j]=R()<.5?-h:h;return p};
  const face=(h)=>{const p=[rr(-h,h),rr(-h,h),rr(-h,h)];p[R()*3|0]=R()<.5?-h:h;return p};
  const g=.68,cell=()=>[(R()*3|0)-1,(R()*3|0)-1,(R()*3|0)-1].map(v=>v*g);
  // application windows: [x, y, z, width, height]
  const W=[[-.12,.08,0,2.1,1.36],[.82,-.42,.55,.82,.98],[-.86,-.62,.4,.86,.56]];
  const line=(x0,y0,x1,y1)=>{const u=R();return[x0+(x1-x0)*u,y0+(y1-y0)*u]};
  const box=(x,y,w,h)=>R()<w/(w+h)?[rr(x,x+w),R()<.5?y:y+h]:[R()<.5?x:x+w,rr(y,y+h)];
  const fill=(x,y,w,h)=>[rr(x,x+w),rr(y,y+h)];
  const main=()=>{const u=R(),l=-1.05,b=-.68;
    if(u<.2)return box(l,b,2.1,1.36);
    if(u<.27)return line(l,.52,1.05,.52);
    if(u<.3){const a=rr(0,6.3),c=l+.09+.09*(R()*3|0);return[c+.022*Math.cos(a),.6+.022*Math.sin(a)]}
    if(u<.35)return line(-.62,b,-.62,.52);
    if(u<.45){const k=R()*6|0;return fill(l+.09,.36-k*.13,[.24,.3,.18,.27,.22,.3][k],.028)}
    if(u<.72){const k=R()*9|0;return fill(-.5+k*.165,-.56,.1,[.2,.34,.27,.46,.4,.58,.5,.7,.78][k]*.72)}
    if(u<.87){const x=rr(-.5,.93);return[x,.14+.16*Math.sin(x*3.1)+.09*x+rr(-.006,.006)]}
    return line(-.5,[-.56,-.36,-.16,.04,.24][R()*5|0],.95,0).map((v,j,a)=>j?[-.56,-.36,-.16,.04,.24][R()*5|0]:v)};
  const chat=()=>{const u=R(),x=-.41,y=-.49;
    if(u<.34)return box(x,y,.82,.98);
    if(u<.52)return fill(x+.3,.2,.44,.17);
    if(u<.76){const k=R()*4|0;return fill(x+.08,.08-k*.09,[.5,.58,.44,.3][k],.03)}
    if(u<.9)return box(x+.08,y+.08,.66,.13);
    return fill(x+.66,y+.115,.05,.06)};
  const kpi=()=>{const u=R();
    if(u<.4)return box(-.43,-.28,.86,.56);
    if(u<.75){const a=Math.PI*(.5-2*.78*R()),q=rr(.13,.17);return[-.2+q*Math.cos(a),q*Math.sin(a)]}
    const k=R()*4|0;return fill(.06,.13-k*.1,[.28,.2,.25,.14][k],.032)};
  for(let i=0;i<n;i++){
    for(let j=0;j<4;j++)rnd[i*4+j]=R();
    put(A[0],i,rr(-3.4,3.4),0,rr(-1.5,1.5));
    // cluster: 27 nodes, requests travelling between them
    const c=cell(),u=R();
    if(u<.16){const k=R()*3|0,e=[...c];if(R()<.25){put(A[1],i,-3,pick([-g,0,g]),pick([-g,0,g]));put(D[0],i,3-g,0,0)}
      else{e[k]+=e[k]>.1?-g:g;put(A[1],i,...c);put(D[0],i,e[0]-c[0],e[1]-c[1],e[2]-c[2])}}
    else{const p=(u<.72?edge:face)(.2);put(A[1],i,c[0]+p[0],c[1]+p[1],c[2]+p[2])}
    // warehouse: sources flow into stacked discs, results flow out
    const v=R(),h=.42;
    if(v<.3){const s=R()*7|0,a=rr(-.02,.02);put(A[2],i,-2.9,(s-3)*.36+a,Math.sin(s*2.1)*.7);put(D[1],i,2.5,-((s-3)*.36)*.72,-Math.sin(s*2.1)*.7)}
    else if(v<.38){const s=R()*3-1|0;put(A[2],i,.8,s*.42+rr(-.01,.01),0);put(D[1],i,1.7,s*.3,0)}
    else{const t=(R()*3|0)-1,a=rr(0,6.2832),y=t*(h+.09);
      const q=R();q<.4?put(A[2],i,.15+.72*Math.cos(a),y+(R()<.5?-h/2:h/2),.72*Math.sin(a))
      :q<.75?put(A[2],i,.15+.72*Math.cos(a),y+rr(-h/2,h/2),.72*Math.sin(a))
      :(()=>{const r=.72*Math.sqrt(R());put(A[2],i,.15+r*Math.cos(a),y+h/2,r*Math.sin(a))})()}
    // application
    const w=R(),k=w<.6?0:w<.82?1:2,p=[main,chat,kpi][k]();put(A[3],i,W[k][0]+p[0],W[k][1]+p[1],W[k][2]);
  }
  return[...A,...D,rnd];
}

function start(){
  const small=innerWidth<820,N=small?36000:90000;
  const vs=`#version 300 es
precision highp float;
layout(location=0)in vec3 a0;layout(location=1)in vec3 a1;layout(location=2)in vec3 a2;layout(location=3)in vec3 a3;
layout(location=4)in vec3 d1;layout(location=5)in vec3 d2;layout(location=6)in vec4 r;
uniform float s,t,dpr,power;uniform vec2 res,off,rot;uniform vec3 m;uniform vec2 mv;uniform float sc;
out vec4 c;
float seg(float i){return smoothstep(0.,1.,clamp((s-i)*1.7-r.x*.7,0.,1.));}
vec3 go(vec3 d,float u){float e=smoothstep(.15,1.,u);return vec3(d.x*u,d.y*e,d.z*e);}
void main(){
  float k1=seg(0.),k2=seg(1.),k3=seg(2.),u=fract(t*.13*(.6+r.y)+r.z);
  vec3 w=a0;w.y=.46*sin(w.x*1.25+t*.35+w.z*.9)*cos(w.x*.45-t*.2)+.24*sin(w.z*2.1+t*.5+w.x)+(r.y-.5)*.05+pow(r.w,14.)*(r.y-.5)*2.4;
  vec3 p=mix(w,a1+go(d1,u),k1);p=mix(p,a2+go(d2,u),k2);p=mix(p,a3,k3);
  float ch=4.*(k1*(1.-k1)+k2*(1.-k2)+k3*(1.-k3));
  p+=ch*.42*vec3(sin(p.y*3.1+r.x*6.3+t),cos(p.z*2.7+r.y*6.3-t),sin(p.x*2.9+r.z*6.3));
  float A=rot.x,B=rot.y;p.xz=mat2(cos(A),sin(A),-sin(A),cos(A))*p.xz;p.yz=mat2(cos(B),-sin(B),sin(B),cos(B))*p.yz;
  float z=5.-p.z,asp=res.x/res.y;vec2 q=p.xy*sc*2.6/z;q+=off*vec2(asp,1.);
  vec2 d=q-m.xy*vec2(asp,1.);float g=exp(-dot(d,d)*22.)*m.z*(.25+r.w);
  q+=g*(normalize(d+1e-4)*.09+vec2(-d.y,d.x)*.7+mv*.5);
  gl_Position=vec4(q/vec2(asp,1.),0.,1.);
  float big=pow(r.w,40.);gl_PointSize=dpr*(1.15+big*2.2)*sc*5./z;
  float hot=(1.-k2)*k1*step(1e-4,dot(d1,d1))+k2*(1.-k3)*step(1e-4,dot(d2,d2));
  float fade=mix(1.,smoothstep(0.,.12,u)*smoothstep(1.,.9,u),hot);
  float b=(.2+.5*r.y+big+g*.8)*smoothstep(7.4,3.6,z)*mix(.62,1.,k1)*fade*power;
  c=vec4(mix(vec3(.9,.95,1.),vec3(${(window.festHot||[1,.36,.13]).map(x=>x.toFixed(3))})*1.9,hot),b);
}`,fs=`#version 300 es
precision mediump float;in vec4 c;out vec4 o;
void main(){float d=length(gl_PointCoord-.5);float a=smoothstep(.5,.15,d)*c.a;o=vec4(c.rgb*a,1.);}`;
  const pr=gl.createProgram();
  for(const[k,src]of[[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){const h=gl.createShader(k);gl.shaderSource(h,src);gl.compileShader(h);
    if(!gl.getShaderParameter(h,gl.COMPILE_STATUS)&&!gl.isContextLost())console.error(gl.getShaderInfoLog(h));gl.attachShader(pr,h)}
  gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){cv.remove();return}
  gl.useProgram(pr);
  shapes(N).forEach((a,i)=>{gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW);gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,i===6?4:3,gl.FLOAT,false,0,0)});
  const U=Object.fromEntries('s t dpr power res off rot m mv sc'.split(' ').map(k=>[k,gl.getUniformLocation(pr,k)]));
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.clearColor(0,0,0,1);

  const steps=[...stage.querySelectorAll('.step')],yaw=[0,.62,-.3,-.42],pitch=[.42,.42,.3,.1];
  let s=0,on=false,raf=0,dpr=1,last=0,t=0;const mt=[0,0],mp=[0,0,0],v=[0,0];
  const lerp=(a,x)=>{const i=Math.min(a.length-2,Math.floor(x));return a[i]+(a[i+1]-a[i])*(x-i)};
  // whole numbers while a text block is centred, the change happens in the gap between two blocks
  const tall=()=>cv.width<=cv.height*1.05;
  const target=()=>{const y=innerHeight*(tall()?.68:.5),c=steps.map(e=>{const b=e.getBoundingClientRect();return b.top+b.height/2});
    let i=c.findLastIndex(x=>x<=y);if(i<0)return 0;if(i>=c.length-1)return c.length-1;
    const f=(y-c[i])/(c[i+1]-c[i]);return i+Math.min(1,Math.max(0,(f-.22)/.56))};
  const size=()=>{dpr=Math.min(devicePixelRatio||1,1.75);cv.width=cv.clientWidth*dpr;cv.height=cv.clientHeight*dpr;gl.viewport(0,0,cv.width,cv.height);if(still.matches)draw(0)};
  function draw(now){
    const dt=Math.min(.05,(now-last)/1000||0);last=now;const calm=still.matches;
    const T=target();s=calm?Math.round(T):s+(T-s)*Math.min(1,dt*7);if(!calm&&!document.body.classList.contains('paused'))t+=dt;
    for(const j of[0,1]){const o=mp[j];mp[j]+=(mt[j]-mp[j])*Math.min(1,dt*9);v[j]+=((mp[j]-o)*6-v[j])*.2}
    mp[2]*=Math.exp(-dt*1.1);
    const wide=!tall(),k=Math.min(1,s);
    gl.clear(gl.COLOR_BUFFER_BIT);gl.uniform1f(U.s,s);gl.uniform1f(U.t,t+20);gl.uniform1f(U.dpr,dpr*(wide?Math.max(1,cv.clientHeight/900):.8));gl.uniform1f(U.power,(small?1.35:1.05)*(1.9-.9*k));
    gl.uniform2f(U.res,cv.width,cv.height);gl.uniform2f(U.off,wide?.4*k:.0,wide?0:.46*k);gl.uniform1f(U.sc,wide?1.12:Math.min(.62,cv.width/cv.height*1.02));
    gl.uniform2f(U.rot,lerp(yaw,s)+(calm?0:Math.sin(t*.28)*.2*k)+mp[0]*.12,lerp(pitch,s)-mp[1]*.08);
    gl.uniform3f(U.m,mp[0],mp[1],calm?0:mp[2]);gl.uniform2f(U.mv,v[0],v[1]);
    gl.drawArrays(gl.POINTS,0,N);
  }
  const loop=n=>{draw(n);raf=on&&!still.matches?requestAnimationFrame(loop):0};
  new ResizeObserver(size).observe(cv);
  new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf){last=performance.now();raf=requestAnimationFrame(loop)}}).observe(stage);
  addEventListener('scroll',()=>{if(on&&still.matches)draw(0)},{passive:true});
  still.addEventListener('change',()=>{if(on&&!raf)raf=requestAnimationFrame(loop)});
  stage.addEventListener('pointermove',e=>{const b=cv.getBoundingClientRect();mt[0]=(e.clientX-b.left)/b.width*2-1;mt[1]=1-(e.clientY-b.top)/b.height*2;mp[2]=Math.min(1,mp[2]+.12)},{passive:true});
  cv.addEventListener('webglcontextlost',()=>cv.remove());
}
