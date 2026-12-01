import os
IG='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1.75" y="1.75" width="12.5" height="12.5" rx="3.5"/><circle cx="8" cy="8" r="3"/><circle cx="11.9" cy="4.1" r=".6" fill="currentColor" stroke="none"/></svg>'
LI='<svg viewBox="0 0 16 16" fill="currentColor"><rect x="1.5" y="5.5" width="2.6" height="9"/><circle cx="2.8" cy="2.8" r="1.5"/><path d="M6.2 5.5h2.5v1.3c.4-.8 1.4-1.5 2.8-1.5 2.4 0 3 1.5 3 3.6v5.6h-2.6V9.6c0-1.1-.2-2-1.4-2-1.3 0-1.7.9-1.7 2.1v4.8H6.2z"/></svg>'
ARR='<svg class="arr" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
LOGO='../assets/campfire-logo@3x.webp'
def founders():
    f=lambda img,name: f'''<article class="founder"><div class="photo"><img src="../assets/{img}"></div><h3>{name}</h3><div class="links"><a class="chip">{IG}Instagram</a><a class="chip">{LI}LinkedIn</a></div></article>'''
    return f'<section class="team"><div class="founders">{f("toby.jpg","Toby Leng")}{f("gavin.jpg","Gavin Cheng")}</div></section>'
BRANDS='''<section class="brands"><h2>300M views generated</h2><ul>
<li><img src="../assets/brand-turbo.svg"></li><li><img class="b-unstuck" src="../assets/brand-unstuck.svg"></li><li><img class="b-phantom" src="../assets/brand-phantom.svg"></li><li><img src="../assets/brand-playad.svg"></li><li><img class="b-ditto" src="../assets/brand-ditto.png"></li></ul></section>
<footer class="foot">© 2026 Campfire</footer>'''

def page(name, css, btn, smoke='', fx='', logo_extra='', team=None, below_btn=''):
    team = founders() if team is None else team
    html=f'''<!doctype html><html><head><meta charset="utf-8"><title>{name}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700&family=Instrument+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="mock.css"><style>{css}</style></head><body>
<div class="wall"></div><div class="floor"></div><div class="horizon"></div>
{smoke}{fx}
<main>
  <div class="logo-box"><img src="{LOGO}">{logo_extra}</div>
  <div class="refl"><img src="{LOGO}"></div>
  <div class="cta">{btn}</div>{below_btn}
  {team}
</main>
{BRANDS}
<script src="mock.js"></script></body></html>'''
    open(name+'.html','w').write(html)

DARK_BTN=f'<a class="btn">Work with Us {ARR}</a>'
FLAME_BTN=f'<a class="btn"><img class="fl" src="flame.png">Work with Us {ARR}</a>'
GLOSS_FLOOR='''--wall-bg:linear-gradient(180deg,#FDF8EC 0%,#FCF3E4 100%);
 --floor-bg:linear-gradient(180deg,#F5E4CC 0%,#F8EAD6 14%,#F6DFC2 55%,#F1C9A0 100%);'''

# 1 glossy floor, cream: the logo stands on a horizon and reflects into a polished floor; deep glossy pill button
page('01-gloss-floor', ':root{'+GLOSS_FLOOR+'}'+
 '.cta::after{content:"";position:absolute;left:12%;right:12%;bottom:-16px;height:14px;border-radius:50%;background:radial-gradient(closest-side,rgba(23,17,12,.28),transparent);filter:blur(4px);z-index:-1}',
 DARK_BTN, smoke='<canvas class="smoke" data-strength=".45" data-glow=".18"></canvas>')

# 2 night campfire: dark warm ground, the logo lit by the fire, wet floor reflection with an ember pool, glowing ember button
page('02-night-fire', ''':root{--wall-bg:radial-gradient(ellipse 90% 70% at 50% 100%,#3B1D0D 0%,#1A0F09 55%,#110A06 100%);
 --floor-bg:radial-gradient(ellipse 46% 60% at 50% 0%,rgba(232,99,43,.30),rgba(232,99,43,0) 70%),linear-gradient(180deg,#1C110B 0%,#120B07 40%,#0B0604 100%);
 --horizon:linear-gradient(180deg,rgba(255,150,80,.18),rgba(0,0,0,0));--text:#FDF8EC;--muted:#9C8E80;--chip-line:rgba(253,248,236,.18);
 --refl-o:.55;--refl-blur:1.6px;--brand-filter:brightness(1.9) saturate(1.05);
 --photo-shadow:0 0 0 1px rgba(255,255,255,.07),0 22px 44px -14px rgba(0,0,0,.8),0 0 50px -12px rgba(232,99,43,.45)}
.logo-box>img{filter:drop-shadow(0 0 22px rgba(255,120,40,.35)) drop-shadow(0 0 70px rgba(232,99,43,.28))}
.btn{color:#fff;background:linear-gradient(180deg,#FFA157 0%,#EE6B2D 48%,#B8361A 100%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.5),inset 0 -3px 8px rgba(120,20,0,.35),0 0 0 1px rgba(255,150,70,.45),0 14px 34px -8px rgba(232,99,43,.75),0 0 70px -10px rgba(255,120,40,.65)}
.btn .fl{filter:brightness(0) invert(1) drop-shadow(0 0 6px rgba(255,230,180,.9))}''',
 FLAME_BTN, smoke='<canvas class="smoke" data-strength=".38" data-color=".80,.73,.66" data-glow=".5"></canvas>',
 fx='<div class="fx" data-n="70" data-area=".05,.95,.45,1"></div>')

# 3 ember button, cream: a charcoal pill whose bottom edge glows like a live coal, the logo's own flame as the icon
EMBER_BTN_CSS=''':root{'''+GLOSS_FLOOR+'''}
.btn{background:linear-gradient(180deg,#34251D 0%,#1A110C 60%,#120C08 100%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.16),inset 0 -12px 16px -10px rgba(255,112,32,.95),inset 0 -2px 0 rgba(255,140,60,.9),0 16px 30px -12px rgba(184,54,26,.6),0 0 40px -12px rgba(255,120,40,.55)}
.cta::after{content:"";position:absolute;left:-10%;right:-10%;bottom:-30px;height:40px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,120,40,.35),transparent);filter:blur(6px);z-index:-1}'''
page('03-ember-button', EMBER_BTN_CSS, FLAME_BTN, smoke='<canvas class="smoke" data-strength=".45" data-glow=".2"></canvas>')

# 3b same, hover: the button catches fire (flames along its top edge, body heats to orange)
FLAMES=''.join(f'<img class="lick" src="flame.png" style="left:{x}%;height:{h}px;transform:translateX(-50%) rotate({r}deg) scaleX({sx});opacity:{o}">' for x,h,r,sx,o in
  [(6,30,-14,1,.9),(17,44,-6,-1,1),(29,36,4,1,.95),(41,52,-3,1,1),(53,40,6,-1,1),(65,50,-5,1,1),(77,38,8,-1,.95),(88,46,12,1,1),(97,28,16,-1,.85)])
page('03b-ember-button-hover', EMBER_BTN_CSS+'''
.btn{background:linear-gradient(180deg,#5A2A12 0%,#8A3514 55%,#C2481B 100%);
 box-shadow:inset 0 1px 0 rgba(255,220,180,.35),inset 0 -14px 18px -8px rgba(255,170,60,.95),0 0 0 1px rgba(255,150,70,.5),0 18px 36px -10px rgba(232,99,43,.8),0 0 80px -6px rgba(255,120,40,.75)}
.lick{position:absolute;bottom:calc(100% - 14px);width:auto;transform-origin:50% 100%;filter:drop-shadow(0 0 8px rgba(255,140,40,.8));z-index:-1}
.btn .fl{filter:brightness(0) invert(1) drop-shadow(0 0 6px rgba(255,220,160,.9))}''',
 f'{FLAMES}<a class="btn"><img class="fl" src="flame.png">Work with Us {ARR}</a>', smoke='<canvas class="smoke" data-strength=".45" data-glow=".2"></canvas>',
 fx='<div class="fx" data-n="26" data-area=".42,.58,.30,.47"></div>')

# 4 lacquered logo: the wood letters get a glossy varnish highlight and a crisp mirror reflection, like the glossy 3D lettering
page('04-lacquered-logo', ':root{'+GLOSS_FLOOR+'--refl-o:.42;--refl-blur:.6px}'+'''
.gloss{position:absolute;inset:0;-webkit-mask:url(../assets/campfire-logo@3x.webp) 0 0/100% 100% no-repeat;mask:url(../assets/campfire-logo@3x.webp) 0 0/100% 100% no-repeat;
 background:linear-gradient(180deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.1) 32%,rgba(255,252,245,.78) 36%,rgba(255,250,240,.5) 41%,rgba(255,255,255,.06) 45%,rgba(255,255,255,0) 52%,rgba(0,0,0,0) 66%,rgba(70,12,0,.32) 82%,rgba(70,12,0,.14) 100%)}
.gloss2{position:absolute;inset:0;-webkit-mask:url(../assets/campfire-logo@3x.webp) 0 0/100% 100% no-repeat;mask:url(../assets/campfire-logo@3x.webp) 0 0/100% 100% no-repeat;
 background:radial-gradient(ellipse 30% 9% at 30% 36%,rgba(255,255,255,.55),transparent 70%),radial-gradient(ellipse 22% 7% at 74% 37%,rgba(255,255,255,.45),transparent 70%)}
.logo-box>img{filter:drop-shadow(0 10px 18px rgba(120,30,0,.18))}
.btn{box-shadow:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -2px 6px rgba(0,0,0,.35),0 0 0 1px rgba(232,99,43,.35),0 16px 30px -12px rgba(23,17,12,.6)}''',
 DARK_BTN, logo_extra='<div class="gloss"></div><div class="gloss2"></div>', smoke='<canvas class="smoke" data-strength=".4" data-glow=".15"></canvas>')

# 5 fire below: the floor fades into the glow of a fire just under the page, embers drift up, ember-orange gloss button
page('05-fire-below', ':root{'+GLOSS_FLOOR+'''--refl-o:.34}
body::after{content:"";position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse 62% 48% at 50% 108%,rgba(255,122,40,.62),rgba(232,99,43,.28) 42%,rgba(232,99,43,0) 72%)}
.btn{color:#fff;background:linear-gradient(180deg,#FFA157 0%,#EE6B2D 48%,#C2401B 100%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.5),inset 0 -3px 8px rgba(120,20,0,.3),0 14px 30px -10px rgba(232,99,43,.7),0 3px 6px rgba(120,30,0,.2)}''',
 f'<a class="btn">Work with Us {ARR}</a>', smoke='<canvas class="smoke" data-strength=".62" data-glow=".45"></canvas>',
 fx='<div class="fx" data-n="55" data-area=".2,.8,.55,1"></div>')

# 6 matchstick: the button is a struck match, the logo's flame burning on its head
page('06-matchstick', ':root{'+GLOSS_FLOOR+'''}
.match{position:relative;display:inline-flex;align-items:center;height:56px;padding:0 30px 0 56px;border-radius:10px;font:600 19px/1 var(--body);color:#3A2414;text-decoration:none;
 background:linear-gradient(180deg,#F3DDBC 0%,#E7C597 45%,#D9AE7C 100%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.6),inset 0 -2px 4px rgba(120,70,20,.25),0 14px 26px -12px rgba(90,40,10,.55),0 2px 4px rgba(90,40,10,.15)}
.match::before{content:"";position:absolute;inset:0;border-radius:inherit;background:repeating-linear-gradient(180deg,rgba(150,95,40,.0) 0 7px,rgba(150,95,40,.12) 7px 8px);pointer-events:none}
.match .head{position:absolute;left:-8px;top:50%;width:44px;height:50px;translate:0 -50%;border-radius:46% 54% 50% 50%/50%;
 background:radial-gradient(circle at 38% 34%,#E0583A 0%,#B3261A 45%,#6E1209 100%);box-shadow:inset 0 2px 3px rgba(255,200,170,.35),0 6px 14px -4px rgba(110,18,9,.6)}
.match .flame{position:absolute;left:-2px;bottom:36px;height:70px;width:auto;filter:drop-shadow(0 0 14px rgba(255,130,40,.7))}
.match .glow{position:absolute;left:-60px;top:-70px;width:180px;height:180px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,150,60,.35),transparent);z-index:-1}
.match .arr{width:17px;height:17px;margin-left:12px}''',
 f'<a class="match"><span class="glow"></span><span class="head"></span><img class="flame" src="flame.png">Work with Us {ARR}</a>',
 smoke='<canvas class="smoke" data-strength=".42" data-glow=".15"></canvas>', below_btn='')

# 7 big hero: the Glosshouse structure, logo huge on the horizon with a long reflection; founders become a compact row
TEAM_ROW=f'''<section class="team row"><div class="pairs">
<div class="pair"><img src="../assets/toby-face.jpg"><div><b>Toby Leng</b><span><a>{IG}</a><a>{LI}</a></span></div></div>
<div class="pair"><img src="../assets/gavin-face.jpg"><div><b>Gavin Cheng</b><span><a>{IG}</a><a>{LI}</a></span></div></div></div></section>'''
page('07-big-hero', ':root{'+GLOSS_FLOOR+'''--pt:120px;--logo-w:1080px;--refl-h:170px;--refl-o:.34;--cta-mt:22px;--team-mt:56px}
.btn{padding:21px 36px;font-size:20px}
.pairs{display:flex;gap:56px}
.pair{display:flex;align-items:center;gap:14px}
.pair img{width:58px;height:58px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px #FDF8EC,0 6px 16px -6px rgba(23,17,12,.35)}
.pair b{display:block;font:700 20px/1.1 var(--display);letter-spacing:-.03em}
.pair span{display:flex;gap:10px;margin-top:6px;color:var(--ash)}
.pair span svg{width:16px;height:16px}''',
 DARK_BTN, team=TEAM_ROW, smoke='<canvas class="smoke" data-strength=".42" data-glow=".18"></canvas>')
print('ok')
