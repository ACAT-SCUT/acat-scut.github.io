(() => {
  const root = document.documentElement;
  const system = matchMedia('(prefers-color-scheme: dark)');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  function get(key) {try { return localStorage.getItem('acat:'+key); } catch { return null; }}
  function put(key,value) {try { localStorage.setItem('acat:'+key,value); } catch {}}
  root.dataset.theme = get('theme') || (system.matches ? 'dark' : 'light');
  document.addEventListener('DOMContentLoaded', initialize);

  function initialize() {
    const rail = document.querySelector('.sidebar');
    if (!rail) return;
    const icons = [
      'M3 10 12 3l9 7v10H3ZM9 20v-7h6v7',
      'M8 3h8M10 3v6L4 19q-1 2 2 2h12q3 0 2-2L14 9V3M8 14h8',
      'M5 3h10l4 4v14H5ZM14 3v5h5M9 12h6M9 16h5',
      'M14 8a4 4 0 1 1-8 0 4 4 0 1 1 8 0ZM2 20v-1a8 6 0 0 1 16 0v1M17 5a4 4 0 0 1 0 7M19 15q3 1 3 5',
      'M3 5h18v14H3ZM3 6l9 7 9-7'
    ];
    function svg(d) {
      return '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="'+d+'"/></svg>';
    }
    rail.querySelectorAll('.site-nav a').forEach((a,i)=>a.insertAdjacentHTML('afterbegin',svg(icons[i])));
    const buttons = document.createElement('div');
    buttons.className = 'view-options';
    rail.querySelector('.lab-identity').append(buttons);
    const theme = document.createElement('button');
    buttons.append(theme);
    const canvas = document.createElement('canvas');
    canvas.setAttribute('aria-hidden','true');
    canvas.className = 'field';
    const header = document.querySelector('.about, .page-head') || document.querySelector('main');
    header.prepend(canvas);
    const ctx = canvas.getContext('2d');
    let t=0, frame=0, last=0, shown=true;
    let mouseX=-1,mouseY=-1;
    function button(b,label,d){
      b.title=label;
      b.setAttribute('aria-label',label);
      b.innerHTML=svg(d);
    }
    function refresh(){
      const dark=root.dataset.theme==='dark';
      document.querySelector('meta[name="theme-color"]').content=dark?'#101823':'#ffffff';
      button(theme,dark?'切换至浅色模式':'切换至深色模式',dark?'M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0ZM12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1':'M21 14a9 9 0 0 1-11-11 9 9 0 1 0 11 11Z');
      cancelAnimationFrame(frame);
      last=0;
      paint();
      if(shown && !document.hidden && !reduce.matches && canvas.clientWidth) frame=requestAnimationFrame(tick);
    }
    theme.onclick=()=>{
      root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';
      put('theme',root.dataset.theme); refresh();
    };
    reduce.addEventListener('change',refresh);
    system.addEventListener('change',()=>{if(!get('theme')){root.dataset.theme=system.matches?'dark':'light';refresh();}});
    // The four custom dot-matrix glyphs are sampled in the same coordinates as the wave field.
    const letters=[
      ['0011100','0110110','1100011','1100011','1111111','1100011','1100011'],
      ['0111110','1100011','1100000','1100000','1100000','1100011','0111110'],
      null,['1111111','1111111','0011100','0011100','0011100','0011100','0011100']
    ];
    letters[2]=letters[0];
    const glyphs=[];
    letters.forEach((rows,k)=>rows.forEach((row,j)=>[...row].forEach((bit,i)=>{
      if(bit==='1')for(let u=0;u<2;u++)for(let v=0;v<2;v++)glyphs.push([(k*8+i)*2+u,j*2+v]);
    })));
    const variant=[...rail.querySelectorAll('.site-nav a')].findIndex(a=>a.hasAttribute('aria-current'));
    function paint(){
      if(!ctx || !canvas.width || !canvas.clientWidth)return;
      const w=canvas.clientWidth,h=canvas.clientHeight;
      const dark=root.dataset.theme==='dark';
      const colors=dark?['#7abaff','#65ddd5','#a2c5fc']:['#145caa','#078d98','#4178bd'];
      ctx.clearRect(0,0,w,h);
      const s=Math.min(w/427,h/116);
      ctx.save();
      ctx.translate(w*.51,h*.49);ctx.scale(s,s);
      function dot(x,y,r,alpha,c){
        if(mouseX>=0 && !reduce.matches){
          const dx=x-(mouseX-w*.51)/s,dy=y-(mouseY-h*.49)/s;
          const f=Math.exp(-(dx*dx+dy*dy)/550);
          x+=dx*f*.65;y+=dy*f*.65;alpha+=f*.18;
        }
        ctx.globalAlpha=Math.max(0,Math.min(1,alpha));ctx.fillStyle=colors[c];
        ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fill();
      }
      for(let j=0;j<22;j++){
        const z=j/21;
        for(let i=-65;i<60;i++){
          const x=i*4+z*5;
          const ang=x*.023+z*2+t*.46+variant*.8;
          const y=22*Math.sin(ang)+13*Math.sin(x*.036-z*2-t*.27)+34*(z-.5);
          const fade=Math.min(1,(x+216)/96,(212-x)/80)*(variant===0 ? Math.max(.12,Math.min(1,(Math.abs(x)-80)/52)) : .34);
          dot(x,y,.74+.44*z,fade*(.26+.2*Math.cos(ang)),j%4===0?1:2);
        }
      }
      const {sin,cos,PI} = Math;
      // Each inner page uses an abstract motif, independent of the actual records.
      if(variant===1){
        // Stacked computational planes.
        for(let layer=-1;layer<=1;layer++)for(let i=-10;i<=10;i++)for(let j=-10;j<=10;j++){
          const a=i*6.7,b=j*6.7,r=.52+sin(t*.36)*.16;
          const x=a*cos(r)-b*sin(r),y=(a*sin(r)+b*cos(r))*.32+layer*21;
          const k=Math.max(Math.abs(i),Math.abs(j));
          dot(x,y,k===10?1.75:1.26,k===10?.88:.43+.29*sin(i*.36+j*.38-t*1.7),layer===0?1:0);
        }
      }else if(variant===2){
        // A curved spread of pages.
        for(let j=0;j<17;j++)for(let i=-39;i<=39;i++){
          const f=Math.abs(i)/39;
          const x=i*(2.55+.5*j/16);
          const y=-8+j*3.8-34*sin(f*PI*.8)+3*sin(t+f*4);
          dot(x,y,1.35,(j%4===0||f===1||f===0)?.9:.34,i<0?0:1);
        }
      }else if(variant===3){
        const pts=Array.from({length:43},(_,i)=>[i*6.5-136+12*sin(i*8+t*.42),37*sin(i*2.39+t*.24)+8*cos(i*6)]);
        pts.forEach(([x,y],i)=>{
          pts.slice(i+1).forEach(([u,v])=>{
            const d=Math.hypot(x-u,y-v);
            if(d<56){ctx.strokeStyle=colors[0];ctx.globalAlpha=(1-d/56)*.67;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.stroke();}
          });
          dot(x,y,1.9+1.5*(1+cos(i*8+t))*.5,.84,i%3);
        });
      }else if(variant===4){
        for(let i=0;i<275;i++){
          const r=(i*.618+t*.08)%1, a=i*2.4+t*.34;
          dot((1-r)*154*cos(a),(1-r)*50*sin(a),1.55,.2+.7*r,i%3);
        }
      }else for(const [i,j] of glyphs){
        const x=(i-30.5)*3.17;
        const y=(j-6.5)*3.17+1.6*Math.sin(x*.04+t*.8);
        dot(x,y,1.26,.72+.21*Math.sin(i*.14-j*.12-t*.86),i>43?1:0);
      }
      ctx.restore();ctx.globalAlpha=1;
    }
    function tick(now){
      if(!last||now-last>40){t+=Math.min(80,now-(last||now))*.001;last=now;paint();}
      frame=requestAnimationFrame(tick);
    }
    if (!ctx) {refresh();return;}
    new ResizeObserver(()=>{
      const ratio=Math.min(2,devicePixelRatio);
      canvas.width=Math.round(canvas.clientWidth*ratio);
      canvas.height=Math.round(canvas.clientHeight*ratio);
      ctx.setTransform(ratio,0,0,ratio,0,0);
      refresh();
    }).observe(canvas);
    new IntersectionObserver(([entry])=>{shown=entry.isIntersecting;refresh();}).observe(canvas);
    canvas.onpointermove=e=>{mouseX=e.offsetX;mouseY=e.offsetY;};
    canvas.onpointerleave=()=>{mouseX=-1;};
    document.addEventListener('visibilitychange', refresh);
    refresh();
  }
})();
