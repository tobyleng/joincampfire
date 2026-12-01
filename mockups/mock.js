// smoke from below (same shader as the sandbox, with colour and strength knobs) + scattered embers
(() => {
  const cv = document.querySelector('canvas.smoke');
  if (cv) {
    const o = cv.dataset; const S = +(o.strength || .6), C = (o.color || '.47,.41,.36').split(',').map(Number), G = +(o.glow || .3);
    const gl = cv.getContext('webgl', { premultipliedAlpha: true, preserveDrawingBuffer: true });
    const fs = `precision highp float; uniform vec2 uRes; uniform float uT; uniform float uS; uniform vec3 uC; uniform float uG;
      float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
      float noise(vec2 p){ vec2 i = floor(p), f = fract(p); vec2 u = f * f * (3. - 2. * f);
        return mix(mix(hash(i), hash(i + vec2(1., 0.)), u.x), mix(hash(i + vec2(0., 1.)), hash(i + vec2(1., 1.)), u.x), u.y); }
      float fbm(vec2 p){ float v = 0., a = .5; mat2 m = mat2(1.6, 1.2, -1.2, 1.6); for (int i = 0; i < 5; i++){ v += a * noise(p); p = m * p; a *= .5; } return v; }
      void main(){ float asp = uRes.x / uRes.y; vec2 f = gl_FragCoord.xy / uRes.y; float y = f.y, t = uT;
        vec2 p = vec2(f.x * 2.2, y * 2. - t * .16);
        vec2 q = vec2(fbm(p + vec2(0., -t * .05)), fbm(p + vec2(5.2, 1.3)));
        vec2 r = vec2(fbm(p + 2.2 * q + vec2(1.7, 9.2) - vec2(0., t * .1)), fbm(p + 2.2 * q + vec2(8.3, 2.8) - vec2(0., t * .08)));
        float n = fbm(p * 1.1 + 1.8 * r); float cols = 0.;
        for (int i = 0; i < 5; i++){ float fi = float(i); float sx = (fi + .5) / 5. * asp + .05 * sin(t * .08 + fi * 2.3);
          float bend = (r.x - .5) * .9 * y + .08 * sin(y * 3.2 - t * .45 + fi * 1.9) * y; float w = .03 + .3 * y; float dx = (f.x - sx - bend) / w;
          cols += exp(-dx * dx) * (.8 + .2 * sin(fi * 3.7 + t * .17)); }
        cols = min(cols, 1.2); float rise = exp(-y * 1.7);
        float body = .3 + .7 * smoothstep(.3, .75, n); body = mix(body, smoothstep(.38, .78, n), smoothstep(0., .5, y));
        float d = cols * body * rise + .12 * smoothstep(.4, .85, n) * exp(-y * 4.);
        float a = clamp(d * uS, 0., .55);
        vec3 smoke = mix(uC, vec3(.78, .43, .22), exp(-y * 6.) * .8);
        float glow = exp(-y * 14.) * uG;
        vec3 c = smoke * a + vec3(.93, .45, .17) * glow * (1. - a);
        gl_FragColor = vec4(c, a + glow * (1. - a)); }`;
    const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); return x; };
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}')); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const l = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
    cv.width = 720; cv.height = 450; gl.viewport(0, 0, 720, 450);
    gl.uniform2f(gl.getUniformLocation(pr, 'uRes'), 720, 450); gl.uniform1f(gl.getUniformLocation(pr, 'uT'), +(o.t || 33));
    gl.uniform1f(gl.getUniformLocation(pr, 'uS'), S); gl.uniform3f(gl.getUniformLocation(pr, 'uC'), ...C); gl.uniform1f(gl.getUniformLocation(pr, 'uG'), G);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  // embers: data-n sparks scattered in a box (x0,x1,y0,y1 as fractions), denser and brighter low down
  document.querySelectorAll('.fx[data-n]').forEach(box => {
    let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const [x0, x1, y0, y1] = (box.dataset.area || '0,1,.5,1').split(',').map(Number);
    for (let i = 0; i < +box.dataset.n; i++) {
      const e = document.createElement('span'); e.className = 'ember';
      const y = y0 + (y1 - y0) * Math.pow(rnd(), .6), x = x0 + (x1 - x0) * rnd();
      const s = 3 + rnd() * 7 * (0.4 + y);
      e.style.cssText = `left:${x * 100}%;top:${y * 100}%;width:${s}px;height:${s}px;opacity:${(.35 + rnd() * .65) * (.3 + .7 * y)}`;
      box.appendChild(e);
    }
  });
})();
