/* Editable, deterministic 30fps scene choreography. seekFrame is the render API. */
const G=window.GEOMETRY, ID=window.CONCEPT;
const clamp=x=>Math.min(1,Math.max(0,x));
const smooth=x=>{x=clamp(x);return x*x*(3-2*x)};
const e=(t,a,b)=>smooth((t-a)/(b-a));
const lerp=(a,b,p)=>a+(b-a)*p;
const fade=(t,a,b,c,d)=>e(t,a,b)*(1-e(t,c,d));
const el=id=>document.getElementById(id);
const attr=(id,name,value)=>{const n=el(id);if(n)n.setAttribute(name,value)};
const opacity=(id,v)=>attr(id,'opacity',clamp(v));
const trans=(id,v)=>attr(id,'transform',v);
const path=p=>'M'+p.map(q=>q.map(v=>v.toFixed(2)).join(',')).join(' L');
function sample(p,n=360){let dist=[0];for(let i=1;i<p.length;i++)dist.push(dist[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));let out=[],j=1;for(let i=0;i<n;i++){let d=dist.at(-1)*i/(n-1);while(j<dist.length-1&&dist[j]<d)j++;let f=(d-dist[j-1])/(dist[j]-dist[j-1]||1);out.push([lerp(p[j-1][0],p[j][0],f),lerp(p[j-1][1],p[j][1],f)])}return out}
const P=sample(G.parallel),R=sample(G.river),AX=sample([[620,548],[1840,548]]);
const mix=(a,b,p)=>a.map((q,i)=>[lerp(q[0],b[i][0],p),lerp(q[1],b[i][1],p)]);
function color(a,b,p){let f=s=>s.match(/\w\w/g).map(v=>parseInt(v,16));let x=f(a.replace('#','')),y=f(b.replace('#',''));return '#'+x.map((v,i)=>Math.round(lerp(v,y[i],p)).toString(16).padStart(2,'0')).join('')}
function draw(id,points,portion=1){attr(id,'d',path(points));let n=el(id);let length=n.getTotalLength();attr(id,'stroke-dasharray',length);attr(id,'stroke-dashoffset',length*(1-clamp(portion)))}
function camera(id,z,target,screen=[1080,515]){let dx=screen[0]-target[0]*z,dy=screen[1]-target[1]*z;trans(id,`translate(${dx} ${dy}) scale(${z})`);return q=>[q[0]*z+dx,q[1]*z+dy]}
function position(id,p){trans(id,`translate(${p[0]} ${p[1]})`)}

function one(t){
 const toRiver=e(t,1.8,2.65),toAxis=e(t,4.3,5.25),turn=e(t,5.7,6.65);
 let m1=1-e(t,1.35,1.65),m2=fade(t,2.7,3.0,4.0,4.28),mapAlpha=Math.max(m1,m2);
 opacity('map-window',mapAlpha);opacity('map-city-labels',mapAlpha);
 opacity('label-38',1-e(t,1.35,1.7));opacity('label-river',fade(t,2.7,3.0,4,4.3));opacity('label-time',e(t,5.05,5.4));
 opacity('transition-label',Math.max(fade(t,1.55,1.8,2.65,2.8),fade(t,4.1,4.3,5.2,5.4)));
 let p=t<4.3?mix(P,R,toRiver):mix(R,AX,toAxis);
 // Restore original projected vertices whenever geography is visible.
 if(m1>.001)p=G.parallel;
 if(m2>.001)p=G.river;
 if(t>5.25){p=p.map(q=>{let s=smooth((q[0]-1210)/260);return [q[0],q[1]-turn*105*s]})}
 attr('hero-line','d',path(p));attr('hero-line','stroke',color('#ab4c38','#396c7c',toRiver*(1-toAxis)));attr('hero-line','stroke-width',lerp(3,5,toRiver*(1-toAxis)));
 attr('hero-line','stroke-dasharray',t<1.65?'14 10':'none');
 attr('hero-line','clip-path',mapAlpha>.001?'url(#map-window-clip)':'none');
 opacity('hero-lake-halo-0',m2);opacity('hero-lake-centerline-0',m2);
 attr('hero-lake-halo-0','clip-path',mapAlpha>.001?'url(#map-window-clip)':'none');
 attr('hero-lake-centerline-0','clip-path',mapAlpha>.001?'url(#map-window-clip)':'none');
 attr('line-memory','d',path(AX));opacity('line-memory',turn*.35);
 opacity('time-year',e(t,5.1,5.55));opacity('time-conclusion',e(t,6.1,6.65));
 opacity('geo-note',mapAlpha);opacity('abstract-note',1-mapAlpha);
}

function two(t){
 opacity('aperture-line',1);attr('aperture-line','stroke','#e2ded0');attr('aperture-line','stroke-width',3);
 let open=e(t,.55,2.15),zoom=e(t,2.6,4.4),fold=e(t,4.65,5.9),turn=e(t,5.9,6.5);
 let z=lerp(1,1.85,zoom),center=[lerp(1080,G.camera_center[0],zoom),lerp(515,G.camera_center[1],zoom)];
 let project=camera('map-camera',z,center,[1080,515]);
 let band=lerp(0,740,open),mid=sample(G.parallel,120);
 let top=mid.map(q=>[q[0],Math.max(220,q[1]-band)]),bottom=mid.map(q=>[q[0],Math.min(932,q[1]+band)]).reverse();
 let aperture=path(top.concat(bottom))+' Z';
 if(fold>0){let w=lerp(1920,0,fold);aperture=`M${960-w/2},220 H${960+w/2} V932 H${960-w/2} Z`}
 attr('aperture-shape','d',aperture);opacity('reveal-map',1-e(t,5.7,5.93));
 let init=sample(G.parallel),linePoints=init;
 if(t<.55)draw('aperture-line',linePoints,e(t,0,.55));
 else if(t<4.65){attr('aperture-line','d',path(init));attr('aperture-line','stroke-dasharray','none');opacity('aperture-line',1-e(t,.65,1.4))}
 else{opacity('aperture-line',e(t,4.65,5.15));let vertical=sample([[960,230],[960,932]]);let axis=sample([[520,552],[1920,552]]);attr('aperture-line','d',path(mix(vertical,axis,turn)));attr('aperture-line','stroke',color('#e2ded0','#b76b4e',turn));attr('aperture-line','stroke-width',lerp(3,5,turn));attr('aperture-line','stroke-dasharray','none')}
 let rp=project(G.river_anchor);position('river-caption',[rp[0]-30,rp[1]-33]);opacity('river-caption',fade(t,2.5,2.9,4.6,4.9));
 opacity('parallel-caption',fade(t,1.7,2.15,2.6,3.0));opacity('aperture-title',1-e(t,4.5,5.0));
 opacity('fold-year',e(t,6.5,6.95));opacity('fold-caption',e(t,5.7,6.25));
 opacity('geo-note',1-e(t,5.35,5.8));opacity('abstract-note',e(t,5.35,5.8));
}

function three(t){
 let impact=e(t,1.45,2.35),depart=e(t,2.6,3.7),mapIn=e(t,3.9,4.3),zoom=e(t,5.45,6.85);
 opacity('year-scene',1-depart);trans('year-up',`translate(${-5*impact} 0)`);trans('year-down',`translate(${27*impact} ${2*impact})`);trans('year-echo-1',`translate(${38+32*impact} ${4*impact})`);trans('year-echo-2',`translate(${63+57*impact} ${8*impact})`);
 document.querySelector('#year-top rect').setAttribute('height',lerp(426,409,impact));document.querySelector('#year-bottom rect').setAttribute('y',lerp(426,433,impact));opacity('year-echo-1',.2*impact);opacity('year-echo-2',.1*impact);
 opacity('end-question',1-e(t,1.6,2.2));opacity('full-stop',1-e(t,1.65,2.65));attr('full-stop','r',lerp(7,54,e(t,1.7,2.65)));attr('full-stop','fill',t>1.7?'none':'#ab4c38');attr('full-stop','stroke','#ab4c38');attr('full-stop','stroke-width',2);
 opacity('opening-title',1-depart);
 let initial=sample([[0,426],[1480,426]]),bent=sample([[0,426],[1230,426],[1390,426],[1570,350],[1920,350]]),p=mix(initial,bent,impact);
 if(t>2.85)p=mix(bent,P,e(t,2.85,3.85));
 draw('time-line',p,t<1.3?e(t,0,1.15):1);opacity('time-line',1-mapIn);
 opacity('context-map',mapIn);opacity('context-header',e(t,3.9,4.35));
 let hydroReveal=e(t,5.25,6.65);
 opacity('context-lake-halo',hydroReveal);opacity('context-lake-centerline',hydroReveal);
 let z=lerp(1,1.36,zoom),center=[lerp(1080,G.camera_center[0],zoom),lerp(515,G.camera_center[1]+65,zoom)];let project=camera('context-camera',z,center,[1080,515]);
 opacity('context-38',lerp(1,.42,zoom));draw('context-river',G.river,e(t,5.25,6.65));
 opacity('context-label-38',fade(t,4.05,4.35,5.25,5.65));opacity('context-label-river',e(t,5.5,5.9));
 let rp=project(G.river_anchor);position('context-river-tag',[rp[0]-30,rp[1]-28]);opacity('context-river-tag',e(t,6.0,6.4));
 opacity('closing-title',e(t,6.45,7.05));opacity('abstract-note',1-mapIn);opacity('geo-note',mapIn);
}

window.seekFrame=frame=>{
 const t=Math.min(239,Math.max(0,Number(frame)))/30;
 if(ID==='MC01')one(t);else if(ID==='MC02')two(t);else three(t);
 window.currentRenderedFrame=frame;
};
document.fonts.ready.then(()=>{window.seekFrame(0);window.renderReady=true;
 if(!new URLSearchParams(location.search).has('render')){let start=null;const tick=time=>{if(start===null)start=time;window.seekFrame(Math.floor((time-start)/1000*30)%240);requestAnimationFrame(tick)};requestAnimationFrame(tick)}
});
