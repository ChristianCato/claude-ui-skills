"""Draws the five repo mascots as self-contained animated SVGs.

    python tools/mascots.py            # writes assets/mascot.svg into each sibling repo

One skeleton (legs, shoes, arms, eyes, shadow, idle bob, blink) so they read as one family;
each character swaps the body and the props. Animation is CSS inside the SVG, so it plays in
GitHub READMEs and on the sites, and stops for anyone who asks for reduced motion.
"""
import os

INK = '#16130f'          # outline, same weight everywhere
W = 6                    # outline width


def svg(title, defs, body, extra_css=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 460" width="360" height="460" role="img" aria-label="{title}">
<title>{title}</title>
<defs>{defs}</defs>
<style>
  .bob {{ animation: bob 2.6s ease-in-out infinite; transform-origin: 180px 440px; }}
  .shadow {{ animation: shadow 2.6s ease-in-out infinite; transform-origin: 180px 440px; }}
  .blink {{ animation: blink 5s infinite; transform-box: fill-box; transform-origin: center; }}
  @keyframes bob {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-7px); }} }}
  @keyframes shadow {{ 0%, 100% {{ transform: scaleX(1); opacity: .16; }} 50% {{ transform: scaleX(.9); opacity: .1; }} }}
  @keyframes blink {{ 0%, 46%, 50%, 100% {{ transform: scaleY(1); }} 48% {{ transform: scaleY(.08); }} }}
  {extra_css}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<ellipse class="shadow" cx="180" cy="440" rx="92" ry="10" fill="#000" opacity=".14"/>
<g class="bob">
{body}
</g>
</svg>
'''


def legs(trousers, shoes='#0e0f11'):
    return f'''
  <path d="M152 372 V418 M208 372 V418" stroke="{INK}" stroke-width="30" stroke-linecap="round"/>
  <path d="M152 372 V418 M208 372 V418" stroke="{trousers}" stroke-width="18" stroke-linecap="round"/>
  <path d="M124 430 q2 -20 30 -20 h8 q6 0 6 10 v10 z" fill="{shoes}" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>
  <path d="M236 430 q-2 -20 -30 -20 h-8 q-6 0 -6 10 v10 z" fill="{shoes}" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>
  <path d="M136 416 q8 -5 18 -4 M224 416 q-8 -5 -18 -4" stroke="#fff" stroke-opacity=".55" stroke-width="3" stroke-linecap="round" fill="none"/>'''


def eye(cx, cy, r=17):
    return f'''<g class="blink"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r + 3}" fill="#fff" stroke="{INK}" stroke-width="{W - 1}"/>
    <circle cx="{cx + 3}" cy="{cy + 2}" r="{r * .5:.1f}" fill="{INK}"/><circle cx="{cx + 6}" cy="{cy - 2}" r="{r * .17:.1f}" fill="#fff"/></g>'''


def arm(path, sleeve, hand='#f2c9a0', cuff=None, cls=''):
    """A sleeve as a thick stroke along `path`, ending in a round hand at the path's last point."""
    end = path.split()[-1].split(',')
    hx, hy = float(end[0]), float(end[1])
    c = f'<circle cx="{hx}" cy="{hy}" r="13" fill="{cuff}" stroke="{INK}" stroke-width="{W - 1}"/>' if cuff else ''
    return f'''<g class="{cls}">
    <path d="{path}" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="{path}" fill="none" stroke="{sleeve}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
    {c}<circle cx="{hx}" cy="{hy}" r="12" fill="{hand}" stroke="{INK}" stroke-width="{W - 1}"/></g>'''


# --------------------------------------------------------------------------------------------
# Security: a padlock secret agent. Black fedora on the shackle, sunglasses with a glint that
# sweeps across, earpiece with a coiled wire, the bottom half in a black suit, white shirt and
# thin tie. Every so often the right hand lifts to the earpiece.
def security():
    suit = '#17191d'
    defs = f'''
  <linearGradient id="gold" x1="0" x2="1"><stop offset="0" stop-color="#c9822a"/><stop offset=".35" stop-color="#f3b94c"/><stop offset="1" stop-color="#e39b33"/></linearGradient>
  <clipPath id="lockBody"><rect x="92" y="168" width="176" height="212" rx="26"/></clipPath>
  <clipPath id="lenses"><path d="M110 212 h64 l-6 40 q-2 8 -12 8 h-28 q-10 0 -12 -8 z M186 212 h64 l-6 40 q-2 8 -12 8 h-28 q-10 0 -12 -8 z"/></clipPath>'''
    css = '''
  .glint { animation: glint 4.2s ease-in-out infinite; }
  @keyframes glint { 0%, 55% { transform: translateX(-90px); } 80%, 100% { transform: translateX(190px); } }
  .ear { animation: ear 7s ease-in-out infinite; transform-origin: 268px 312px; }
  @keyframes ear { 0%, 70%, 100% { transform: rotate(0deg); } 76%, 90% { transform: rotate(-16deg); } }
  .hat { animation: hat 7s ease-in-out infinite; transform-origin: 180px 82px; }
  @keyframes hat { 0%, 20%, 34%, 100% { transform: rotate(-5deg); } 26% { transform: rotate(-9deg) translateY(-4px); } }'''
    body = f'''
  {legs(suit)}
  <!-- shackle -->
  <path d="M128 176 V112 a52 52 0 0 1 104 0 V176" fill="none" stroke="{INK}" stroke-width="42" stroke-linecap="round"/>
  <path d="M128 176 V112 a52 52 0 0 1 104 0 V176" fill="none" stroke="#9aa1a9" stroke-width="30" stroke-linecap="round"/>
  <path d="M121 170 V112 a59 59 0 0 1 40 -56" fill="none" stroke="#dfe3e7" stroke-width="7" stroke-linecap="round"/>
  <!-- left arm on the hip, behind the body -->
  {arm('M100,310 70,338 96,362', suit, hand='#0f1012', cuff='#ffffff')}
  <!-- lock body -->
  <rect x="92" y="168" width="176" height="212" rx="26" fill="url(#gold)" stroke="{INK}" stroke-width="{W}"/>
  <g clip-path="url(#lockBody)">
    <rect x="92" y="168" width="22" height="212" fill="#000" opacity=".12"/>
    <path d="M232 186 q18 40 6 96" stroke="#fff" stroke-opacity=".35" stroke-width="8" stroke-linecap="round" fill="none"/>
    <!-- suit on the bottom half -->
    <path d="M86 300 H274 V390 H86 Z" fill="{suit}"/>
    <path d="M150 300 L180 352 L210 300 Z" fill="#f4f4f2"/>
    <path d="M180 306 l-7 9 7 40 7 -40 z" fill="#0b0c0e"/>
    <path d="M150 300 L180 352 M210 300 L180 352" stroke="#3a3e46" stroke-width="5"/>
    <path d="M150 300 l-14 26 22 -4 M210 300 l14 26 -22 -4" fill="#22252b" stroke="#3a3e46" stroke-width="3" stroke-linejoin="round"/>
    <circle cx="180" cy="364" r="4" fill="#3a3e46"/><rect x="222" y="318" width="22" height="5" rx="2" fill="#f4f4f2"/>
  </g>
  <rect x="92" y="168" width="176" height="212" rx="26" fill="none" stroke="{INK}" stroke-width="{W}"/>
  <!-- sunglasses -->
  <path d="M104 214 H256" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
  <path d="M110 212 h64 l-6 40 q-2 8 -12 8 h-28 q-10 0 -12 -8 z M186 212 h64 l-6 40 q-2 8 -12 8 h-28 q-10 0 -12 -8 z" fill="#101215" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>
  <g clip-path="url(#lenses)"><g class="glint"><path d="M110 270 l36 -64 h16 l-36 64 z M134 270 l36 -64 h6 l-36 64 z" fill="#fff" opacity=".7"/></g></g>
  <!-- smirk -->
  <path d="M152 290 q22 12 46 -4" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
  <path d="M198 286 l6 -3" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
  <!-- earpiece and coiled wire -->
  <path d="M270 236 c10 4 8 14 0 16 c10 4 8 14 0 16 c10 4 8 14 0 16 c10 4 8 14 -6 20" fill="none" stroke="#d9dde2" stroke-width="3" stroke-linecap="round"/>
  <circle cx="268" cy="232" r="7" fill="#d9dde2" stroke="{INK}" stroke-width="3"/>
  <!-- right arm: lifts to the earpiece now and then -->
  {arm('M262,312 292,300 284,262', suit, hand='#0f1012', cuff='#ffffff', cls='ear')}
  <!-- fedora -->
  <g class="hat">
    <path d="M128 80 q4 -48 22 -50 q30 -8 60 0 q18 2 22 50 z" fill="#111214" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>
    <path d="M150 36 q30 12 60 0" fill="none" stroke="#2b2e34" stroke-width="5" stroke-linecap="round"/>
    <path d="M130 66 q50 10 100 0 l2 12 q-52 10 -104 0 z" fill="#2b2e34"/>
    <ellipse cx="180" cy="82" rx="96" ry="15" fill="#111214" stroke="{INK}" stroke-width="{W}"/>
    <path d="M102 80 q78 12 156 0" fill="none" stroke="#3a3e46" stroke-width="3"/>
  </g>'''
    return svg('Claude security skills mascot: a padlock secret agent in a black suit, hat and sunglasses', defs, body, css)


# --------------------------------------------------------------------------------------------
# QA: an inspector. A tick-box body, deerstalker hat, and a magnifying glass that drifts in
# front of one eye and makes it huge.
def qa():
    coat = '#8a6a45'
    defs = '<clipPath id="qaBody"><rect x="92" y="150" width="176" height="230" rx="28"/></clipPath><clipPath id="lens"><circle cx="0" cy="0" r="34"/></clipPath>'
    css = '''
  .glass { animation: glass 5.5s ease-in-out infinite; }
  @keyframes glass { 0%, 100% { transform: translate(0, 0) rotate(0deg); } 45%, 60% { transform: translate(-22px, -6px) rotate(-6deg); } }
  .tick { stroke-dasharray: 140; animation: tick 5.5s ease-in-out infinite; }
  @keyframes tick { 0%, 15% { stroke-dashoffset: 140; } 35%, 100% { stroke-dashoffset: 0; } }'''
    body = f'''
  {legs('#5d4630', '#2a1f15')}
  {arm('M100,300 70,330 92,356', coat, cuff='#f4efe2')}
  <rect x="92" y="150" width="176" height="230" rx="28" fill="#f4efe2" stroke="{INK}" stroke-width="{W}"/>
  <g clip-path="url(#qaBody)">
    <rect x="92" y="150" width="20" height="230" fill="#000" opacity=".07"/>
    <!-- trench coat on the bottom half, belted -->
    <path d="M86 296 H274 V390 H86 Z" fill="{coat}"/>
    <path d="M180 296 V390 M150 296 l30 30 30 -30" fill="none" stroke="#5d4630" stroke-width="5" stroke-linejoin="round"/>
    <rect x="86" y="334" width="188" height="12" fill="#5d4630"/><rect x="172" y="331" width="16" height="18" rx="3" fill="none" stroke="#d9c28f" stroke-width="4"/>
  </g>
  <rect x="92" y="150" width="176" height="230" rx="28" fill="none" stroke="{INK}" stroke-width="{W}"/>
  <!-- the tick that draws itself on the chest -->
  <path class="tick" d="M150 266 l20 20 42 -46" fill="none" stroke="#d96a3b" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  {eye(140, 210)}
  <path d="M150 238 q0 0 0 0" />
  <!-- deerstalker -->
  <path d="M104 162 q8 -70 76 -72 q68 2 76 72 z" fill="#a98256" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>
  <path d="M116 150 q64 -40 128 0 M128 124 q52 -28 104 0" fill="none" stroke="#7d5c38" stroke-width="4"/>
  <path d="M180 162 q-46 -2 -68 14 q30 6 68 -2 z" fill="#a98256" stroke="{INK}" stroke-width="{W - 1}" stroke-linejoin="round"/>
  <circle cx="180" cy="90" r="7" fill="#7d5c38" stroke="{INK}" stroke-width="4"/>
  <!-- right arm with the magnifying glass over the right eye -->
  <g class="glass">
    {arm('M262,300 292,296 268,250', coat, cuff='#f4efe2')}
    <path d="M262 246 L240 222" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>
    <path d="M262 246 L240 222" stroke="#6b4b2b" stroke-width="8" stroke-linecap="round"/>
    <g transform="translate(220 202)">
      <circle r="34" fill="#e9f2f5"/>
      <g clip-path="url(#lens)"><g transform="scale(1.9)"><g class="blink"><circle cx="0" cy="2" r="11" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="2" cy="3" r="5.5" fill="{INK}"/><circle cx="4" cy="1" r="1.8" fill="#fff"/></g></g></g>
      <circle r="34" fill="none" stroke="{INK}" stroke-width="9"/><circle r="34" fill="none" stroke="#c9ced4" stroke-width="4"/>
      <path d="M-18 -20 q8 -8 18 -10" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none"/>
    </g>
  </g>
  <path d="M150 312 q0 0 0 0"/>
  <path d="M134 246 q14 10 28 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'''
    return svg('Claude QA skills mascot: an inspector in a deerstalker with a magnifying glass and a tick on its chest', defs, body, css)


# --------------------------------------------------------------------------------------------
# UI: a designer. The navy app-icon body from the ui logo, a coral beret, a striped scarf,
# paint flecks, and a brush that paints a coral stroke in the air.
def ui():
    navy, coral = '#161b26', '#e0533f'
    defs = '<clipPath id="uiBody"><rect x="92" y="160" width="176" height="220" rx="40"/></clipPath>'
    css = '''
  .brush { animation: brush 4s ease-in-out infinite; transform-origin: 262px 300px; }
  @keyframes brush { 0%, 100% { transform: rotate(0deg); } 50% { transform: rotate(-14deg); } }
  .stroke { stroke-dasharray: 120; animation: paint 4s ease-in-out infinite; }
  @keyframes paint { 0%, 20% { stroke-dashoffset: 120; opacity: 1; } 55% { stroke-dashoffset: 0; opacity: 1; } 90%, 100% { stroke-dashoffset: 0; opacity: 0; } }'''
    body = f'''
  {legs('#2b3346')}
  {arm('M100,300 70,330 92,356', '#f4f6fb')}
  <rect x="92" y="160" width="176" height="220" rx="40" fill="{navy}" stroke="{INK}" stroke-width="{W}"/>
  <g clip-path="url(#uiBody)">
    <rect x="92" y="160" width="20" height="220" fill="#fff" opacity=".05"/>
    <!-- smock on the bottom half, with paint flecks -->
    <path d="M86 300 H274 V390 H86 Z" fill="#f4f6fb"/>
    <path d="M86 300 H274" stroke="#d6dae4" stroke-width="4"/>
    <circle cx="128" cy="330" r="6" fill="{coral}"/><circle cx="214" cy="352" r="5" fill="#f3b94c"/><circle cx="160" cy="364" r="4" fill="#5b8def"/>
    <rect x="200" y="314" width="34" height="24" rx="5" fill="none" stroke="#d6dae4" stroke-width="4"/>
  </g>
  <rect x="92" y="160" width="176" height="220" rx="40" fill="none" stroke="{INK}" stroke-width="{W}"/>
  {eye(148, 222)}{eye(212, 222)}
  <path d="M158 262 q22 18 44 0" fill="#fff" stroke="#f4f6fb" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- striped scarf -->
  <path d="M96 292 q84 22 168 0 v16 q-84 22 -168 0 z" fill="{coral}" stroke="{INK}" stroke-width="{W - 1}" stroke-linejoin="round"/>
  <path d="M126 298 v16 M156 302 v16 M186 303 v16 M216 301 v16 M246 296 v16" stroke="#f4f6fb" stroke-width="5"/>
  <path d="M226 304 l12 46 l14 -4 l-8 -42 z" fill="{coral}" stroke="{INK}" stroke-width="{W - 1}" stroke-linejoin="round"/>
  <!-- beret -->
  <path d="M100 172 q-6 -38 52 -46 q70 -8 104 28 q8 14 -10 20 q-70 -16 -146 -2 z" fill="{coral}" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>
  <path d="M182 122 l4 -14" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
  <path d="M120 150 q50 -24 110 -10" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="6" stroke-linecap="round"/>
  <!-- right arm with the brush -->
  <path class="stroke" d="M300 200 q30 -30 50 4" fill="none" stroke="{coral}" stroke-width="10" stroke-linecap="round"/>
  <g class="brush">
    {arm('M262,304 294,296 292,256', '#f4f6fb')}
    <path d="M292 256 L308 208" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
    <path d="M292 256 L308 208" stroke="#c99a5b" stroke-width="7" stroke-linecap="round"/>
    <path d="M304 214 l4 -14 q6 -10 10 2 l-4 16 z" fill="{coral}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
  </g>'''
    return svg('Claude UI skills mascot: a designer in a coral beret and striped scarf, painting with a brush', defs, body, css)


# --------------------------------------------------------------------------------------------
# PPC: a cursor. An arrow-pointer body with a headset and mic, a lanyard badge, and a click
# ripple that pulses from its tip.
def ppc():
    navy, coral = '#161b26', '#e0533f'
    shape = 'M120 120 L120 372 L172 322 L206 394 L240 378 L206 308 L278 300 Z'
    defs = f'<clipPath id="cursor"><path d="{shape}"/></clipPath>'
    css = '''
  .ripple { animation: ripple 2.2s ease-out infinite; transform-origin: 120px 120px; }
  .ripple.two { animation-delay: 1.1s; }
  @keyframes ripple { 0% { transform: scale(.2); opacity: .9; } 100% { transform: scale(1.6); opacity: 0; } }
  .wave { animation: wave 3s ease-in-out infinite; transform-origin: 262px 318px; }
  @keyframes wave { 0%, 100% { transform: rotate(0deg); } 50% { transform: rotate(-18deg); } }'''
    body = f'''
  <circle class="ripple" cx="120" cy="120" r="40" fill="none" stroke="{coral}" stroke-width="6"/>
  <circle class="ripple two" cx="120" cy="120" r="40" fill="none" stroke="{coral}" stroke-width="6"/>
  {legs('#2b3346')}
  {arm('M126,300 92,320 104,350', '#f4f6fb')}
  <path d="{shape}" fill="{navy}" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>
  <g clip-path="url(#cursor)">
    <path d="M114 300 H290 V400 H114 Z" fill="#f4f6fb"/>
    <path d="M150 300 l22 22 22 -22" fill="none" stroke="#d6dae4" stroke-width="4"/>
  </g>
  <path d="{shape}" fill="none" stroke="{INK}" stroke-width="{W}" stroke-linejoin="round"/>
  <path d="M128 140 L128 230" stroke="#fff" stroke-opacity=".18" stroke-width="8" stroke-linecap="round"/>
  {eye(150, 232, 15)}{eye(196, 252, 15)}
  <path d="M152 278 q18 14 36 2" fill="none" stroke="#f4f6fb" stroke-width="5" stroke-linecap="round"/>
  <!-- headset -->
  <path d="M120 230 q4 -86 92 -40" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>
  <path d="M120 230 q4 -86 92 -40" fill="none" stroke="#3a4152" stroke-width="5" stroke-linecap="round"/>
  <rect x="110" y="222" width="18" height="30" rx="7" fill="{coral}" stroke="{INK}" stroke-width="4"/>
  <path d="M126 248 q16 30 36 34" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
  <circle cx="164" cy="283" r="5" fill="{coral}" stroke="{INK}" stroke-width="3"/>
  <!-- lanyard and badge -->
  <path d="M150 300 l26 40 26 -40" fill="none" stroke="{coral}" stroke-width="5"/>
  <rect x="162" y="336" width="30" height="36" rx="5" fill="#fff" stroke="{INK}" stroke-width="4"/>
  <path d="M168 350 h18 M168 358 h12" stroke="{navy}" stroke-width="3" stroke-linecap="round"/>
  <g class="wave">{arm('M240,316 270,306 276,270', '#f4f6fb')}</g>'''
    return svg('Claude PPC skills mascot: a cursor arrow wearing a headset and a lanyard badge, with a click ripple', defs, body, css)


# --------------------------------------------------------------------------------------------
# Marketing: an analyst. The dark green tile from the mkt logo, a waistcoat and amber tie, the
# logo's rising amber line on its head, and a report card in one hand whose bars grow.
def marketing():
    green, amber, cream = '#14211c', '#e8a33a', '#f2f5f1'
    defs = '<clipPath id="mktBody"><rect x="92" y="160" width="176" height="220" rx="36"/></clipPath>'
    css = '''
  .bar { transform-box: fill-box; transform-origin: bottom; animation: grow 4s ease-in-out infinite; }
  .bar.b2 { animation-delay: .25s; } .bar.b3 { animation-delay: .5s; }
  @keyframes grow { 0%, 10% { transform: scaleY(.15); } 40%, 85% { transform: scaleY(1); } 100% { transform: scaleY(.15); } }
  .trend { stroke-dasharray: 90; animation: trend 4s ease-in-out infinite; }
  @keyframes trend { 0%, 30% { stroke-dashoffset: 90; } 60%, 85% { stroke-dashoffset: 0; } 100% { stroke-dashoffset: 90; } }
  .card { animation: card 4s ease-in-out infinite; transform-origin: 262px 304px; }
  @keyframes card { 0%, 100% { transform: rotate(0deg); } 50% { transform: rotate(-6deg); } }'''
    body = f'''
  {legs('#2f5546')}
  {arm('M100,304 70,334 96,360', '#2f5546', cuff=cream)}
  <rect x="92" y="160" width="176" height="220" rx="36" fill="{green}" stroke="{INK}" stroke-width="{W}"/>
  <g clip-path="url(#mktBody)">
    <rect x="92" y="160" width="20" height="220" fill="#fff" opacity=".05"/>
    <!-- shirt, waistcoat and tie on the bottom half -->
    <path d="M86 300 H274 V390 H86 Z" fill="{cream}"/>
    <path d="M86 300 H150 L180 356 V390 H86 Z M274 300 H210 L180 356 V390 H274 Z" fill="#2f5546"/>
    <path d="M150 300 L180 356 L210 300" fill="none" stroke="#1f3a30" stroke-width="4" stroke-linejoin="round"/>
    <path d="M180 304 l-8 10 8 34 8 -34 z" fill="{amber}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
    <circle cx="180" cy="366" r="4" fill="{amber}"/><circle cx="180" cy="380" r="4" fill="{amber}"/>
    <rect x="112" y="326" width="24" height="5" rx="2" fill="{cream}"/>
  </g>
  <rect x="92" y="160" width="176" height="220" rx="36" fill="none" stroke="{INK}" stroke-width="{W}"/>
  {eye(148, 222)}{eye(212, 222)}
  <path d="M158 262 q22 18 44 0" fill="#fff" stroke="{cream}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- the logo's rising line, sprouting from the head -->
  <path d="M134 146 L158 128 L182 138 L216 110" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M134 146 L158 128 L182 138 L216 110" fill="none" stroke="{amber}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M198 108 H218 V128" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M198 108 H218 V128" fill="none" stroke="{amber}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- right arm holding a report card with growing bars -->
  <g class="card">
    {arm('M262,304 292,296 290,262', '#2f5546', cuff=cream)}
    <rect x="266" y="190" width="78" height="66" rx="9" fill="#fff" stroke="{INK}" stroke-width="{W - 1}"/>
    <path d="M276 244 H334" stroke="#d6dccf" stroke-width="3"/>
    <rect class="bar" x="280" y="226" width="12" height="18" rx="2" fill="#9fb8a9"/>
    <rect class="bar b2" x="298" y="214" width="12" height="30" rx="2" fill="#5f8c78"/>
    <rect class="bar b3" x="316" y="200" width="12" height="44" rx="2" fill="{amber}"/>
    <path class="trend" d="M278 220 L298 206 L314 210 L336 194" fill="none" stroke="{green}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  </g>'''
    return svg('Claude marketing skills mascot: an analyst in a waistcoat and amber tie, holding a report card with rising bars', defs, body, css)


if __name__ == '__main__':
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    root = os.path.dirname(here)
    for repo, make in [('claude-security-skills', security), ('claude-qa-skills', qa), ('claude-ui-skills', ui), ('claude-ppc-skills', ppc), ('claude-marketing-skills', marketing)]:
        out = os.path.join(root, repo, 'assets', 'mascot.svg')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(make())
        print('wrote', out)
