# Wow: Transitions and Visuals That Stop the Scroll

Use this after the base system works. Pick **one signature visual and one signature transition** per page, then add 2–3 supporting moments. Stacking ten effects reads as noise; one orchestrated spectacle reads as craft.

## Guardrails (always)
- Content works with no JS and no animation. Effects enhance, never gate.
- Wrap motion in `@media (prefers-reduced-motion: no-preference)` or add the reduce override; replace effects with static equivalents.
- Animate `transform`, `opacity`, `filter` only; cap blur radius; keep canvas/WebGL to one per page at `devicePixelRatio` max 2.
- Pause offscreen work with `IntersectionObserver`; stop `requestAnimationFrame` when the tab is hidden.
- Touch devices: skip cursor-only effects. Test on a mid-range phone size; target 60fps.
- Keep text readable over any effect (scrim, blend mode, or solid plate).

## Signature transitions

**1. Cross-page View Transitions (zero JS for multi-page sites)**
```css
@view-transition { navigation: auto; }
::view-transition-old(root){ animation: fade-out .35s ease-in both; }
::view-transition-new(root){ animation: clip-in .6s cubic-bezier(.16,1,.3,1) both; }
@keyframes clip-in{ from{ clip-path: circle(0% at var(--x,50%) var(--y,50%)); } to{ clip-path: circle(150% at var(--x,50%) var(--y,50%)); } }
@keyframes fade-out{ to{ opacity:0; } }
.card img{ view-transition-name: hero-img; } /* shared element morph between pages */
```
Same-page SPA: `document.startViewTransition(() => updateDOM())`. Set `--x/--y` from the click position for a circular reveal.

**2. Scroll-driven storytelling (CSS only)**
```css
@supports (animation-timeline: scroll()) {
  .progress{ transform-origin:0 50%; animation: grow linear both; animation-timeline: scroll(root); }
  @keyframes grow{ from{ transform: scaleX(0) } to{ transform: scaleX(1) } }
  .parallax{ animation: drift linear both; animation-timeline: view(); }
  @keyframes drift{ from{ translate:0 12vh } to{ translate:0 -12vh } }
}
```
Pin and scrub: a `position: sticky` stage inside a tall section, children animate with `animation-timeline: view()` or a named `scroll-timeline`.

**3. Curtain / clip-path section reveals**
`clip-path: inset(0 0 100% 0)` to `inset(0)` as a section enters, with the image inside scaling from 1.2 to 1. Feels cinematic.

**4. Text choreography**
Split headline into words or characters (`<span style="--i:n">`), stagger translate-up plus blur-to-sharp (`filter: blur(12px)` to `0`). Add a mask line-reveal: each line in an `overflow:hidden` wrapper, inner moves from `translateY(110%)` to `0`.

**5. Page loader as intro**
A 1–1.5s typographic preloader (counter 0 to 100, then the panel slides away revealing the hero). Skip on repeat visits (`sessionStorage`) and never block content longer than 1.5s.

## Signature visuals

**A. Shader backdrop (WebGL, no libraries)** — a flowing gradient/noise field behind the hero. Single fullscreen triangle, fragment shader with time and mouse uniforms.
```js
const c=document.querySelector('canvas'), gl=c.getContext('webgl');
const vs=`attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}`;
const fs=`precision mediump float;uniform vec2 r,m;uniform float t;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
void main(){vec2 uv=gl_FragCoord.xy/r;vec2 q=uv*3.+vec2(t*.1,0.)+(m-.5)*.4;
 float v=n(q+n(q+t*.15));vec3 a=vec3(.05,.04,.12),b=vec3(.95,.35,.25),d=vec3(.2,.6,1.);
 gl_FragColor=vec4(mix(mix(a,b,v),d,n(q*2.-t*.1)*.5),1.);}`;
function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o;}
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);gl.useProgram(pr);
const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
const U=k=>gl.getUniformLocation(pr,k);let mx=.5,my=.5;
addEventListener('pointermove',e=>{mx=e.clientX/innerWidth;my=1-e.clientY/innerHeight});
function size(){const d=Math.min(devicePixelRatio,2);c.width=c.clientWidth*d;c.height=c.clientHeight*d;gl.viewport(0,0,c.width,c.height);}
size();addEventListener('resize',size);
(function f(ts){gl.uniform2f(U('r'),c.width,c.height);gl.uniform2f(U('m'),mx,my);gl.uniform1f(U('t'),ts/1000);gl.drawArrays(gl.TRIANGLES,0,3);requestAnimationFrame(f)})(0);
```
Give the canvas a CSS gradient fallback behind it.

**B. Magnetic cursor + spotlight** — a radial gradient that follows the pointer via CSS variables:
```css
.spot{ background: radial-gradient(500px circle at var(--mx) var(--my), rgb(255 255 255/.12), transparent 40%); }
```
```js
addEventListener('pointermove',e=>{document.documentElement.style.setProperty('--mx',e.clientX+'px');document.documentElement.style.setProperty('--my',e.clientY+'px')});
```
Magnetic buttons: on `pointermove` over a button, translate it by 0.25x the offset from its center; spring back on leave.

**C. 3D tilt cards with glare** — `transform: perspective(900px) rotateX(var(--rx)) rotateY(var(--ry))`, set angles from pointer position (max 10deg), add a moving radial-gradient glare layer.

**D. Infinite marquee** — duplicate the row, `animation: scroll 30s linear infinite` on `translateX(-50%)`; reverse direction on alternate rows; slow on hover.

**E. Kinetic giant type** — headline at 14–20vw, `mix-blend-mode: difference` over imagery, letters that react to scroll velocity (`skewY` proportional to scroll delta, eased).

**F. Aurora / mesh gradients** — 3–4 blurred radial blobs (`filter: blur(80px)`) drifting on long keyframes behind a grain overlay (SVG `feTurbulence` as data-URI at 6% opacity). Cheaper than WebGL and strong.

**G. Animated number and chart reveals** — count-up on enter, SVG paths drawn with `stroke-dashoffset`, bars growing from the baseline with stagger.

**H. Horizontal scroll gallery** — vertical scroll drives `translateX` of a wide track inside a sticky stage (scroll-driven animation or JS with `transform`); end with a snap to the next section.

**I. Particle / constellation canvas** — 60–120 points drifting, lines between neighbors under 120px, repelled by pointer. Cap count by viewport area.

**J. Three.js scenes** — only when the brief calls for 3D (product viewer, globe). Lazy-load from a CDN module import after first paint, with a static poster image fallback.

## Combos that work
| Page type | Signature visual | Signature transition |
|---|---|---|
| Dev tool / AI | Shader backdrop (A) + spotlight cards (B) | Scroll-pinned product walkthrough |
| Studio / portfolio | Kinetic giant type (E) | Cross-page circular View Transition |
| Product launch | Mesh aurora (F) + 3D tilt (C) | Curtain section reveals |
| Brand / lifestyle | Horizontal gallery (H) | Text choreography (4) |
| Event / music | Marquee (D) + particles (I) | Loader intro (5) |

## Performance budget for wow
- First paint and hero text visible within 1s without any effect running.
- Effects initialize after `requestIdleCallback` or first interaction.
- Total effect JS under 15KB without libraries; if using a library (GSAP, Lenis, Three), load it deferred and only where used.
- Verify with a screenshot at rest, one mid-animation, and one with reduced motion enabled.
