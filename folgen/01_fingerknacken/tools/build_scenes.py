#!/usr/bin/env python3
"""Erzeugt index.html + compositions/<szene>.html für Folge 1 (Fingerknacken).
Farben/Schriften/Safe Zones nach bibel.md. Alle Zeiten in Sekunden (Video-Zeit)."""
import pathlib
B = pathlib.Path(__file__).resolve().parent.parent
V = B/"video"; C = V/"compositions"; C.mkdir(parents=True, exist_ok=True)

PAPER, INK, NIGHT, GREEN, CORAL, YELLOW, SKY, FOG, WHITE = "#F5F0E6","#1A1D33","#0F1430","#B8F135","#FF4F2E","#FFC83D","#7FB2FF","#8A8FB0","#FFFFFF"
DUR = 34.6

# Szenen: id, start, dauer (absolute Video-Zeit)
SCENES = [
 ("hook",     0.00, 4.45),
 ("innen",    4.40, 6.05),
 ("zug",     10.25, 3.60),
 ("blase",   13.85, 2.90),
 ("mrt",     16.55, 3.90),
 ("streit",  20.45, 2.50),
 ("warten",  22.95, 3.00),
 ("haende",  25.95, 3.95),
 ("ergebnis",29.90, 2.65),
 ("schluss", 32.40, 2.20),
]

FONTS = """
@font-face { font-family: "Bricolage"; src: url("assets/fonts/BricolageGrotesque-800.ttf"); font-weight: 800; }
@font-face { font-family: "JBMono"; src: url("assets/fonts/JetBrainsMono-700.ttf"); font-weight: 700; }
@font-face { font-family: "InterSB"; src: url("assets/fonts/Inter-600.ttf"); font-weight: 600; }
"""
BASECSS = FONTS + f"""
#root {{ position: absolute; inset: 0; overflow: hidden; }}
.full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
.paper {{ background: {PAPER}; }}
.night {{ background: {NIGHT}; }}
svg {{ position: absolute; left: 0; top: 0; overflow: visible; }}
.mono {{ font-family: "JBMono", monospace; font-weight: 700; }}
.bric {{ font-family: "Bricolage", sans-serif; font-weight: 800; }}
.glow {{ filter: drop-shadow(0 0 9px rgba(184,241,53,0.55)); }}
.scanbar {{ position: absolute; left: 0; top: -14px; width: 1080px; height: 14px; background: {GREEN};
  box-shadow: 0 0 24px 8px rgba(184,241,53,0.65), 0 0 70px 18px rgba(184,241,53,0.3); }}
"""

def hand_shapes(p):
    return f'''<g transform="translate(-128,140) rotate(-38)"><g class="{p}-thumb"><rect x="-33" y="-215" width="66" height="235" rx="33"/></g></g>
      <rect x="-112" y="150" width="215" height="200" rx="20"/>
      <rect x="-150" y="-70" width="280" height="300" rx="64"/>
      <g class="{p}-idx"><rect x="-150" y="-330" width="62" height="320" rx="31"/></g>
      <rect x="-82" y="-372" width="62" height="362" rx="31"/>
      <rect x="-14" y="-348" width="62" height="338" rx="31"/>
      <rect x="54" y="-272" width="58" height="262" rx="29"/>'''

def hand(p, line=INK, fill=WHITE, sw=14):
    """Hand-Silhouette (rechte Hand, Handrücken). Zwei Durchgänge: Kontur, dann Fläche -> nur Außenkontur bleibt."""
    s = hand_shapes(p)
    return f'''<g class="{p}-hand"><g fill="{line}" stroke="{line}" stroke-width="{sw}" stroke-linejoin="round">{s}</g><g fill="{fill}">{s}</g></g>'''

def joint(p, fluid=0.0, caps_draw=False):
    dash = 'stroke-dasharray="1 2" stroke-dashoffset="1"' if caps_draw else ''
    return f'''<g id="{p}-jt" class="glow">
      <path id="{p}-caps" d="M-120,-70 Q-120,-150 -40,-150 L40,-150 Q120,-150 120,-70 L120,70 Q120,150 40,150 L-40,150 Q-120,150 -120,70 Z" fill="{SKY}" fill-opacity="{fluid}" stroke="{GREEN}" stroke-width="5" pathLength="1" {dash}/>
      <g id="{p}-up"><path d="M-75,-340 Q-75,-360 -55,-360 L55,-360 Q75,-360 75,-340 L75,-80 Q84,-44 62,-38 Q0,-64 -62,-38 Q-84,-44 -75,-80 Z" fill="{NIGHT}" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round"/>
        <path d="M-42,-330 L-42,-110 M42,-330 L42,-110" stroke="{GREEN}" stroke-width="3" stroke-opacity="0.45" fill="none"/></g>
      <g id="{p}-low"><path d="M-80,250 L-80,70 C-80,8 -45,-12 0,-12 C45,-12 80,8 80,70 L80,250 Z" fill="{NIGHT}" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round"/>
        <path d="M-46,240 L-46,80 M46,240 L46,80" stroke="{GREEN}" stroke-width="3" stroke-opacity="0.45" fill="none"/></g>
    </g>'''

def label(id_, x, y, text, anchor="start", size=34, color=WHITE, line=None):
    ln = ""
    if line:
        x1,y1,x2,y2 = line
        ln = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{FOG}" stroke-width="3"/>'
    return f'<g id="{id_}" opacity="0">{ln}<text x="{x}" y="{y}" text-anchor="{anchor}" class="mono" font-size="{size}" fill="{color}">{text}</text></g>'

def arrow(id_, x1, y1, x2, y2, color=WHITE, w=10):
    """Pfeil, der 'gezeichnet' wird (Linie wächst), runde Spitze."""
    import math
    a = math.atan2(y2-y1, x2-x1); L = 30
    hx1, hy1 = x2 - L*math.cos(a-0.5), y2 - L*math.sin(a-0.5)
    hx2, hy2 = x2 - L*math.cos(a+0.5), y2 - L*math.sin(a+0.5)
    return f'''<g id="{id_}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">
      <path class="ar-l" d="M{x1},{y1} L{x2},{y2}" pathLength="1" stroke-dasharray="1 2" stroke-dashoffset="1"/>
      <path class="ar-h" d="M{hx1:.1f},{hy1:.1f} L{x2},{y2} L{hx2:.1f},{hy2:.1f}" opacity="0"/></g>'''

def draw_arrow(id_, t, d=0.25):
    return f'''tl.fromTo("#{id_} .ar-l", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: {d}, ease: "power2.out"}}, {t});
    tl.fromTo("#{id_} .ar-h", {{opacity: 0}}, {{opacity: 1, duration: 0.05}}, {t}+{d}-0.05);'''

def pop(sel, t, d=0.3, s0=0.0):
    """Rein: ease-out mit max. 5 % Überschwingen (back.out(1.2) ~ 5 %)."""
    return f'tl.fromTo("{sel}", {{opacity: 0, scale: {s0}, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: {d}, ease: "back.out(1.2)"}}, {t});'

def lab_in(id_, t):
    return f'tl.fromTo("#{id_}", {{opacity: 0, x: -14}}, {{opacity: 1, x: 0, duration: 0.3, ease: "power3.out"}}, {t});'

def scene(sid, dur, body, js, extra_css=""):
    return f'''<template>
  <style>{BASECSS}{extra_css}</style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {js}
    tl.set({{}}, {{}}, {dur});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''

def wipe_in(wrap, t=0.0):
    # Wisch in Bewegungsrichtung, 6 Frames
    return f'tl.fromTo("#{wrap}", {{x: 1080}}, {{x: 0, duration: 0.2, ease: "power2.out"}}, {t});'

def breathe(sel, t, d, amt=1.012, reps=None):
    reps = reps or max(1, int(d/0.9))
    return f'tl.fromTo("{sel}", {{scale: 1}}, {{scale: {amt}, duration: {d/(reps+1):.3f}, ease: "sine.inOut", yoyo: true, repeat: {reps}, transformOrigin: "50% 50%"}}, {t});'

HX, HY = 490, 830           # Hand-Position im Hook (Fingergrundgelenk Zeigefinger bei ca. 371, 790)
KX, KY = HX-119, HY-40      # Knöchel absolut
CAM = dict(scale=1.8, x=475-KX, y=800-KY)  # Zoom: Knöchel landet auf Hauptobjekt-Mitte (475, 800)

files = {}

# ---------------------------------------------------------------- 1 HOOK (0–4.45)
files["hook"] = scene("hook", 4.45, f'''
    <div class="full paper"></div>
    <div id="hook-cam" class="full">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920">
        <g transform="translate({HX},{HY})">{hand("hook")}
          <g id="hook-crack" stroke="{INK}" stroke-width="8" stroke-linecap="round">
            <line x1="-172" y1="-52" x2="-212" y2="-70"/><line x1="-176" y1="-28" x2="-222" y2="-26"/><line x1="-170" y1="-6" x2="-206" y2="16"/>
          </g>
          <circle id="hook-dot" cx="-119" cy="-40" r="22" fill="{CORAL}" stroke="{INK}" stroke-width="5" opacity="0"/>
        </g>
      </svg>
    </div>
    <svg width="1080" height="1920" viewBox="0 0 1080 1920">
      <g transform="translate(735,610) rotate(-32)"><g id="hook-bone" opacity="0">
        <path d="M-100,-16 L100,-16 A30,30 0 1 1 112,-40 A30,30 0 1 1 132,0 A30,30 0 1 1 112,40 A30,30 0 1 1 100,16 L-100,16 A30,30 0 1 1 -112,40 A30,30 0 1 1 -132,0 A30,30 0 1 1 -112,-40 A30,30 0 1 1 -100,-16 Z" fill="{WHITE}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
        <path d="M-6,-24 L8,-6 L-8,6 L6,24" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
      </g></g>
      <g id="hook-x" stroke="{CORAL}" stroke-width="22" stroke-linecap="round" fill="none">
        <path id="hook-x1" d="M625,500 L845,720" pathLength="1" stroke-dasharray="1 2" stroke-dashoffset="1"/>
        <path id="hook-x2" d="M845,500 L625,720" pathLength="1" stroke-dasharray="1 2" stroke-dashoffset="1"/>
      </g>
      <g id="hook-loupe" opacity="0" fill="none" stroke="{INK}">
        <circle cx="475" cy="800" r="150" stroke-width="12"/>
        <line x1="582" y1="907" x2="700" y2="1025" stroke-width="30" stroke-linecap="round"/>
      </g>
      <text id="hook-knack" x="300" y="560" text-anchor="middle" class="bric" font-size="96" fill="{YELLOW}" stroke="{INK}" stroke-width="12" paint-order="stroke" opacity="0">KNACK!</text>
      <text id="hook-q" x="740" y="560" class="bric" font-size="190" fill="{INK}" opacity="0" text-anchor="middle">?</text>
    </svg>''', f'''
    // Frame 1: Zeigefinger biegt sich schon (Bewegung ab Frame 1)
    tl.fromTo(".hook-idx", {{scaleY: 0.97, transformOrigin: "50% 90%"}}, {{scaleY: 0.72, duration: 0.56, ease: "power2.in"}}, 0);
    tl.fromTo(".hook-thumb", {{rotation: 0, transformOrigin: "50% 100%"}}, {{rotation: 16, duration: 0.56, ease: "power2.in"}}, 0);
    // 0,6 s Knack: Ruck + Knack-Linien
    tl.to(".hook-idx", {{scaleY: 0.66, duration: 0.05, ease: "none"}}, 0.58);
    tl.to(".hook-idx", {{scaleY: 0.7, duration: 0.2, ease: "power2.out"}}, 0.63);
    tl.fromTo("#hook-crack", {{opacity: 0, scale: 0.3, transformOrigin: "100% 50%"}}, {{opacity: 1, scale: 1, duration: 0.12, ease: "power3.out"}}, 0.58);
    tl.to("#hook-crack", {{opacity: 0, duration: 0.2}}, 1.6);
    tl.fromTo("#hook-knack", {{opacity: 0, scale: 0.4, rotation: -14, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, rotation: -8, duration: 0.18, ease: "back.out(1.2)"}}, 0.58);
    tl.to("#hook-knack", {{opacity: 0, scale: 0.85, duration: 0.2, ease: "power2.in"}}, 1.75);
    tl.fromTo("#hook-cam", {{x: 0}}, {{x: 9, duration: 0.033, ease: "none"}}, 0.58);
    tl.to("#hook-cam", {{x: 0, duration: 0.033, ease: "none"}}, 0.613);
    // 0,95 s Knochen mit Riss -> 1,25 s Koralle-X ("bricht nichts")
    {pop("#hook-bone", 0.95, 0.3, 0.6)}
    tl.to("#hook-x1", {{strokeDashoffset: 0, duration: 0.13, ease: "power2.out"}}, 1.25);
    tl.to("#hook-x2", {{strokeDashoffset: 0, duration: 0.13, ease: "power2.out"}}, 1.38);
    tl.fromTo("#hook-bone", {{rotation: 0}}, {{rotation: -6, duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: 1}}, 1.3);
    tl.to(["#hook-bone", "#hook-x"], {{opacity: 0, scale: 0.85, transformOrigin: "50% 50%", duration: 0.2, ease: "power2.in"}}, 2.45);
    // 2,0 s Gasblase ploppt am Gelenk
    {pop("#hook-dot", 2.0, 0.3)}
    // Finger entspannt sich langsam wieder (Bewegung halten)
    tl.to(".hook-idx", {{scaleY: 0.9, duration: 1.2, ease: "sine.inOut"}}, 1.0);
    tl.to(".hook-thumb", {{rotation: 4, duration: 1.2, ease: "sine.inOut"}}, 1.0);
    // 2,85 s Kamera-Zoom auf das Fingergrundgelenk (12 Frames, ease-out)
    tl.fromTo("#hook-cam", {{scale: 1, x: 0, y: 0, transformOrigin: "{KX}px {KY}px"}}, {{scale: {CAM['scale']}, x: {CAM['x']}, y: {CAM['y']}, duration: 0.4, ease: "expo.out"}}, 2.85);
    // Lupe schiebt sich über das Gelenk
    tl.fromTo("#hook-loupe", {{opacity: 0, x: 260, y: 300}}, {{opacity: 1, x: 0, y: 0, duration: 0.4, ease: "power3.out"}}, 3.15);
    tl.fromTo("#hook-dot", {{scale: 1}}, {{scale: 1.15, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 3}}, 3.3);
    tl.fromTo("#hook-q", {{opacity: 0, scale: 0.5, rotation: -20, transformOrigin: "50% 80%"}}, {{opacity: 1, scale: 1, rotation: 8, duration: 0.3, ease: "back.out(1.2)"}}, 3.7);
''')

# ---------------------------------------------------------------- 2 INNEN / SCAN (4.4–10.45)
JX, JY = 475, 760
files["innen"] = scene("innen", 6.05, f'''
    <div class="full paper"></div>
    <div id="innen-cam" class="full">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920">
        <g transform="translate(475,800) scale({CAM['scale']}) translate(119,40)">{hand("innen")}
          <circle cx="-119" cy="-40" r="22" fill="{CORAL}" stroke="{INK}" stroke-width="5"/></g>
      </svg>
    </div>
    <svg width="1080" height="1920" viewBox="0 0 1080 1920"><g id="innen-loupe" fill="none" stroke="{INK}">
        <circle cx="475" cy="800" r="150" stroke-width="12"/>
        <line x1="582" y1="907" x2="700" y2="1025" stroke-width="30" stroke-linecap="round"/></g></svg>
    <div id="innen-night" class="full night">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920">
        <g id="innen-xray"><g transform="translate(475,800) scale(1.06) translate(-475,-800)">
          <g transform="translate(475,800) scale({CAM['scale']}) translate(119,40)" class="glow">{hand("innenx", line=GREEN, fill=NIGHT, sw=7)}
            <circle cx="-119" cy="-40" r="22" fill="{CORAL}"/></g></g></g>
        <g transform="translate({JX},{JY})"><g id="innen-jwrap">{joint("innen", 0.0, True)}</g></g>
        {label("innen-l1", 655, 572, "KNOCHEN", line=(552,560,640,560))}
        {label("innen-l2", 655, 1002, "KNOCHEN", line=(558,990,640,990))}
        {label("innen-l3", 300, 692, "KAPSEL", anchor="end", line=(312,680,352,680))}
        {label("innen-l4", 120, 880, "GELENK-", line=(320,900,372,850))}
        <g id="innen-l4b" opacity="0"><text x="120" y="922" class="mono" font-size="34" fill="{WHITE}">FLÜSSIGKEIT</text></g>
        <g transform="translate(770,790)"><g id="innen-hinge" opacity="0" class="glow" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linejoin="round">
          <rect x="-90" y="-50" width="84" height="100" rx="14"/>
          <g id="innen-hflap"><rect x="6" y="-50" width="84" height="100" rx="14"/></g>
          <circle cx="0" cy="0" r="14" fill="{NIGHT}"/>
        </g></g>
        <path id="innen-drop" d="M770,610 C790,640 796,652 796,664 A26,26 0 1 1 744,664 C744,652 750,640 770,610 Z" fill="{SKY}" opacity="0"/>
      </svg>
    </div>
    <div id="innen-bar" class="scanbar"></div>''', f'''
    // Startbild = Endbild des Hooks (Zoom aufs Gelenk)
    tl.fromTo("#innen-cam", {{scale: 1, transformOrigin: "475px 800px"}}, {{scale: 1.06, duration: 0.6, ease: "sine.inOut"}}, 0);
    tl.to("#innen-loupe", {{opacity: 0, scale: 1.25, transformOrigin: "475px 800px", duration: 0.2, ease: "power2.in"}}, 0.1);
    // Joint startet klein (im Finger), Scan-Balken 0,6–1,13 (16 Frames) von oben nach unten
    tl.set("#innen-jwrap", {{scale: 0.62, y: 60, transformOrigin: "50% 50%"}}, 0);
    tl.fromTo("#innen-night", {{clipPath: "inset(0% 0% 100% 0%)"}}, {{clipPath: "inset(0% 0% 0% 0%)", duration: 16/30, ease: "power1.inOut"}}, 0.6);
    tl.fromTo("#innen-bar", {{y: 0, opacity: 1}}, {{y: 1934, duration: 16/30, ease: "power1.inOut"}}, 0.6);
    tl.set("#innen-bar", {{opacity: 0}}, 0.6 + 16/30);
    // Röntgen-Hand (gleiche Lage wie die Papier-Hand) blendet aus, sobald der Querschnitt groß wird
    tl.to("#innen-xray", {{opacity: 0, duration: 0.25, ease: "power2.in"}}, 1.2);
    // Rein-Zoom auf den Querschnitt
    tl.to("#innen-jwrap", {{scale: 1, y: 0, duration: 0.4, ease: "expo.out"}}, 1.2);
    // 6,1 s Knochen-Labels
    {lab_in("innen-l1", 1.7)}
    {lab_in("innen-l2", 1.85)}
    tl.fromTo("#innen-up", {{y: 0}}, {{y: -8, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 1}}, 1.7);
    tl.fromTo("#innen-low", {{y: 0}}, {{y: 8, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 1}}, 1.85);
    // 7,35 s Kapsel zeichnet sich
    tl.to("#innen-caps", {{strokeDashoffset: 0, duration: 0.5, ease: "power2.inOut"}}, 2.95);
    {lab_in("innen-l3", 3.3)}
    // 8,2 s Gelenkflüssigkeit füllt den Spalt
    tl.to("#innen-caps", {{fillOpacity: 0.8, duration: 0.45, ease: "power2.out"}}, 3.8);
    {lab_in("innen-l4", 4.0)}
    {lab_in("innen-l4b", 4.05)}
    // 9,35 s Scharnier + Öltropfen
    {pop("#innen-hinge", 4.95, 0.3, 0.5)}
    tl.fromTo("#innen-hflap", {{rotation: 0, transformOrigin: "0% 50%"}}, {{rotation: -35, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: 2}}, 5.25);
    tl.fromTo("#innen-drop", {{opacity: 0, y: -60}}, {{opacity: 1, y: 60, duration: 0.45, ease: "power2.in"}}, 5.1);
    tl.to("#innen-drop", {{opacity: 0, scaleX: 1.6, scaleY: 0.4, transformOrigin: "50% 100%", duration: 0.15}}, 5.55);
    {breathe("#innen-jwrap", 1.7, 4.3, 1.015)}
''')

# ---------------------------------------------------------------- 3 ZUG (10.25–13.85)
ZX, ZY = 420, 790
files["zug"] = scene("zug", 3.6, f'''
    <div id="zug-wrap" class="full night">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920">
        <g transform="translate({ZX},{ZY}) scale(0.9)">{joint("zug", 0.8)}</g>
        {arrow("zug-a1", ZX, 450, ZX, 300)}
        {arrow("zug-a2", ZX, 1040, ZX, 1150)}
        <g transform="translate(745,700) scale(1.35)"><g id="zug-gauge" opacity="0">
          <circle r="88" fill="{NIGHT}" stroke="{WHITE}" stroke-width="8"/>
          <g stroke="{WHITE}" stroke-width="5" stroke-linecap="round">
            <line x1="0" y1="-70" x2="0" y2="-56"/><line x1="49" y1="-49" x2="40" y2="-40"/><line x1="70" y1="0" x2="56" y2="0"/>
            <line x1="-49" y1="-49" x2="-40" y2="-40"/><line x1="-70" y1="0" x2="-56" y2="0"/><line x1="49" y1="49" x2="40" y2="40"/><line x1="-49" y1="49" x2="-40" y2="40"/></g>
          <g id="zug-needle"><circle r="62" fill="none" stroke="none"/><line x1="0" y1="0" x2="0" y2="-62" stroke="{GREEN}" stroke-width="9" stroke-linecap="round"/></g>
          <circle r="11" fill="{GREEN}"/>
        </g></g>
        <text id="zug-druck" x="745" y="895" text-anchor="middle" class="mono" font-size="54" fill="{YELLOW}" opacity="0">DRUCK ↓</text>
      </svg>
    </div>''', f'''
    {wipe_in("zug-wrap")}
    {draw_arrow("zug-a1", 0.35)}
    {draw_arrow("zug-a2", 0.4)}
    tl.fromTo(["#zug-a1", "#zug-a2"], {{opacity: 1}}, {{opacity: 0.35, duration: 0.3}}, 2.1);
    // Knochen auseinander, Kapsel dehnt sich (scale-y 1 -> 1,3)
    tl.fromTo("#zug-up", {{y: 0}}, {{y: -60, duration: 1.3, ease: "power2.inOut"}}, 0.45);
    tl.fromTo("#zug-low", {{y: 0}}, {{y: 30, duration: 1.3, ease: "power2.inOut"}}, 0.45);
    tl.fromTo("#zug-caps", {{scaleY: 1, transformOrigin: "50% 50%"}}, {{scaleY: 1.3, duration: 1.4, ease: "power2.inOut"}}, 0.55);
    // 12,6 s Druck-Anzeige, Nadel kippt nach unten
    {pop("#zug-gauge", 2.3, 0.3, 0.5)}
    tl.fromTo("#zug-needle", {{rotation: 35, transformOrigin: "50% 50%"}}, {{rotation: 205, duration: 0.6, ease: "power2.inOut"}}, 2.6);
    tl.fromTo("#zug-druck", {{opacity: 0, y: -16}}, {{opacity: 1, y: 0, duration: 0.25, ease: "power3.out"}}, 2.75);
    tl.fromTo("#zug-druck", {{y: 0}}, {{y: 10, duration: 0.2, ease: "sine.inOut", yoyo: true, repeat: 1}}, 3.05);
''')

# ---------------------------------------------------------------- 4 BLASE + KNACK (13.85–16.75)
import math
dots = [(-100,-70),(100,-55),(-98,40),(102,70),(-60,-140),(55,-150),(-100,120),(96,140),(-30,105),(35,-120),(-104,-10),(104,10),(0,130),(-70,160)]
dots_svg = "".join(f'<circle class="blase-dot" cx="{x}" cy="{y}" r="8" fill="{GREEN}" opacity="0"/>' for x,y in dots)
bursts = "".join(f'<line x1="{math.cos(a)*80:.0f}" y1="{math.sin(a)*80:.0f}" x2="{math.cos(a)*125:.0f}" y2="{math.sin(a)*125:.0f}"/>' for a in [i*math.pi/4+0.39 for i in range(8)])
files["blase"] = scene("blase", 2.9, f'''
    <div class="full night"></div>
    <div id="blase-cam" class="full">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920">
        <g transform="translate(475,760) scale(1.1)">{joint("blase", 0.8)}
          <g id="blase-dots" class="glow">{dots_svg}</g>
          <g transform="translate(0,-45)">
            <circle id="blase-ring" r="60" fill="none" stroke="{WHITE}" stroke-width="6" opacity="0"/>
            <g id="blase-burst" stroke="{WHITE}" stroke-width="8" stroke-linecap="round" opacity="0">{bursts}</g>
            <circle id="blase-bub" r="54" fill="{CORAL}" opacity="0"/>
          </g>
        </g>
      </svg>
    </div>''', f'''
    tl.set("#blase-up", {{y: -60}}, 0); tl.set("#blase-low", {{y: 30}}, 0);
    tl.set("#blase-caps", {{scaleY: 1.3, transformOrigin: "50% 50%"}}, 0);
    tl.fromTo("#blase-cam", {{scale: 1, transformOrigin: "475px 760px"}}, {{scale: 1.12, duration: 2.3, ease: "sine.inOut"}}, 0);
    // gelöstes Gas: Punkte tauchen auf und driften zur Mitte
    tl.fromTo(".blase-dot", {{opacity: 0, scale: 0, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: 0.25, ease: "back.out(1.2)", stagger: 0.04}}, 0.05);
    tl.to(".blase-dot", {{x: (i, el) => (0 - parseFloat(el.getAttribute("cx"))) * 0.35, y: (i, el) => (-45 - parseFloat(el.getAttribute("cy"))) * 0.35, duration: 1.6, ease: "sine.inOut"}}, 0.4);
    // 15,85 s: schießen zusammen
    tl.to(".blase-dot", {{x: (i, el) => 0 - parseFloat(el.getAttribute("cx")), y: (i, el) => -45 - parseFloat(el.getAttribute("cy")), scale: 0.4, duration: 0.3, ease: "power3.in"}}, 2.03);
    tl.set(".blase-dot", {{opacity: 0}}, 2.33);
    // 16,2 s KNACK: Koralle-Blase ploppt in einem Frame auf (5 % Überschwingen), Bild-Ruck 2 Frames
    tl.fromTo("#blase-bub", {{opacity: 0, scale: 0.2, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1.05, duration: 1/30, ease: "none"}}, 2.33);
    tl.to("#blase-bub", {{scale: 1, duration: 0.15, ease: "power2.out"}}, 2.33 + 1/30);
    tl.fromTo("#blase-ring", {{opacity: 1, scale: 0.9, transformOrigin: "50% 50%"}}, {{opacity: 0, scale: 2.6, duration: 0.35, ease: "power2.out", immediateRender: false}}, 2.33);
    tl.fromTo("#blase-burst", {{opacity: 1, scale: 0.7, transformOrigin: "50% 50%"}}, {{opacity: 0, scale: 1.5, duration: 0.3, ease: "power2.out", immediateRender: false}}, 2.33);
    tl.to("#blase-cam", {{x: 14, y: -8, duration: 1/30, ease: "none"}}, 2.33);
    tl.to("#blase-cam", {{x: -8, y: 6, duration: 1/30, ease: "none"}}, 2.33 + 1/30);
    tl.to("#blase-cam", {{x: 0, y: 0, duration: 1/30, ease: "none"}}, 2.33 + 2/30);
    tl.to("#blase-up", {{y: -72, duration: 0.08}}, 2.33); tl.to("#blase-up", {{y: -64, duration: 0.2}}, 2.41);
''')

# ---------------------------------------------------------------- 5 MRT (16.55–20.45)
def mini_gap(cx, cy, bub=None, squash=False):
    b = ""
    if bub:
        b = f'<circle cx="{cx}" cy="{cy}" r="{bub}" fill="{CORAL}"/>'
    return f'''<path d="M{cx-45},{cy-80} L{cx-45},{cy-28} Q{cx},{cy-40} {cx+45},{cy-28} L{cx+45},{cy-80}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M{cx-48},{cy+80} L{cx-48},{cy+34} Q{cx},{cy+12} {cx+48},{cy+34} L{cx+48},{cy+80}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round"/>{b}'''
fx = [145, 370, 595]
frames = ""
for i,(x,bub) in enumerate(zip(fx,[None,30,24])):
    frames += f'<g id="mrt-f{i}" opacity="0"><rect x="{x}" y="955" width="210" height="160" fill="{NIGHT}" stroke="{WHITE}" stroke-width="4"/><g class="glow">{mini_gap(x+105, 1035, bub)}</g></g>'
holes = "".join(f'<rect x="{135+k*48}" y="{y}" width="22" height="12" rx="3" fill="{WHITE}" opacity="0.6"/>' for k in range(15) for y in (934, 1124))
files["mrt"] = scene("mrt", 3.9, f'''
    <div id="mrt-wrap" class="full night">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920">
        <g id="mrt-cam">
        <g id="mrt-ring" class="glow">
          <rect x="120" y="585" width="710" height="40" rx="12" fill="{NIGHT}" stroke="{GREEN}" stroke-width="5"/>
          <path d="M475,365 A195,195 0 1 1 474.9,365 Z M475,450 A110,110 0 1 0 475.1,450 Z" fill="{NIGHT}" fill-rule="evenodd" stroke="{GREEN}" stroke-width="6" pathLength="1" stroke-dasharray="1 2" stroke-dashoffset="1"/>
          <g id="mrt-sweep"><path d="M475,412 A148,148 0 0 1 623,560" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linecap="round" stroke-dasharray="4 18"/></g>
        </g>
        <text id="mrt-year" x="475" y="880" text-anchor="middle" class="mono" font-size="120" fill="{YELLOW}" opacity="0">2000</text>
        <g id="mrt-strip" opacity="0"><rect x="120" y="925" width="710" height="220" fill="none" stroke="{WHITE}" stroke-width="5" rx="8"/>{holes}</g>
        {frames}
        </g>
      </svg>
    </div>''', f'''
    {wipe_in("mrt-wrap")}
    tl.to("#mrt-ring path:nth-of-type(1)", {{strokeDashoffset: 0, duration: 0.5, ease: "power2.out"}}, 0.15);
    tl.fromTo("#mrt-ring rect", {{x: -600}}, {{x: 0, duration: 0.45, ease: "power3.out"}}, 0.3);
    tl.fromTo("#mrt-sweep", {{rotation: 0, svgOrigin: "475 560"}}, {{rotation: 720, duration: 3.6, ease: "none"}}, 0.2);
    tl.fromTo("#mrt-cam", {{scale: 1, transformOrigin: "475px 760px"}}, {{scale: 1.04, duration: 3.9, ease: "sine.inOut"}}, 0);
    // 17,75 s Jahreszahl zählt hoch 2000 -> 2015 (15 Frames)
    tl.fromTo("#mrt-year", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.2, ease: "power3.out"}}, 1.15);
    const yr = {{v: 2000}}; const yrEl = document.querySelector("#mrt-year");
    tl.fromTo(yr, {{v: 2000}}, {{v: 2015, duration: 0.5, ease: "power1.out", onUpdate: () => {{ yrEl.textContent = String(Math.round(yr.v)); }}}}, 1.2);
    tl.fromTo("#mrt-year", {{scale: 1}}, {{scale: 1.05, transformOrigin: "50% 50%", duration: 0.12, yoyo: true, repeat: 1}}, 1.7);
    // Filmstreifen: leer -> Blase -> Blase bleibt
    tl.fromTo("#mrt-strip", {{opacity: 0, x: 300}}, {{opacity: 1, x: 0, duration: 0.3, ease: "power3.out"}}, 1.85);
    {pop("#mrt-f0", 2.0, 0.25, 0.7)}
    {pop("#mrt-f1", 2.35, 0.25, 0.7)}
    {pop("#mrt-f2", 2.7, 0.25, 0.7)}
''')

# ---------------------------------------------------------------- 6 STREIT (20.45–22.95)
def stub(cx, cy):
    return f'''<path d="M{cx-60},{cy-230} L{cx-60},{cy-78} Q{cx},{cy-100} {cx+60},{cy-78} L{cx+60},{cy-230}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M{cx-62},{cy+220} L{cx-62},{cy+90} Q{cx},{cy+62} {cx+62},{cy+90} L{cx+62},{cy+220}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round"/>'''
files["streit"] = scene("streit", 2.5, f'''
    <div class="full night"></div>
    <svg width="1080" height="1920" viewBox="0 0 1080 1920">
      <g class="glow">{stub(250,700)}{stub(700,700)}</g>
      <circle id="streit-b1" cx="250" cy="700" r="60" fill="{CORAL}" opacity="0"/>
      <g transform="translate(700,700)"><g id="streit-b2" opacity="0">
        <path d="M-50,0 A50,50 0 0 0 50,0 Q50,-34 30,-42 Q0,-6 -30,-42 Q-50,-34 -50,0 Z" fill="{CORAL}"/>
        <circle cx="-62" cy="-48" r="9" fill="{CORAL}"/><circle cx="64" cy="-52" r="7" fill="{CORAL}"/><circle cx="4" cy="-62" r="6" fill="{CORAL}"/></g></g>
      {label("streit-l1", 250, 990, "ENTSTEHEN", anchor="middle", size=36)}
      {label("streit-l2", 700, 990, "ZERFALLEN", anchor="middle", size=36)}
      <text id="streit-q" x="475" y="780" text-anchor="middle" class="bric" font-size="230" fill="{WHITE}" opacity="0">?</text>
    </svg>''', f'''
    tl.fromTo("#streit-b1", {{opacity: 1, scale: 0, transformOrigin: "50% 50%"}}, {{scale: 1.05, duration: 0.35, ease: "back.out(1.2)"}}, 0.05);
    tl.to("#streit-b1", {{scale: 1, duration: 0.15}}, 0.4);
    {lab_in("streit-l1", 0.2)}
    tl.fromTo("#streit-b2", {{opacity: 1, scaleY: 1.1, scaleX: 0.95, transformOrigin: "50% 50%"}}, {{scaleY: 0.75, scaleX: 1.1, duration: 0.3, ease: "power2.in", yoyo: true, repeat: 4}}, 0.35);
    {lab_in("streit-l2", 0.5)}
    tl.fromTo("#streit-q", {{opacity: 0, scale: 0.4, rotation: 0, transformOrigin: "50% 75%"}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.2)"}}, 0.75);
    tl.fromTo("#streit-q", {{rotation: -12}}, {{rotation: 12, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: 4}}, 0.8);
    tl.fromTo("#streit-b1", {{x: 0}}, {{x: 6, duration: 0.2, yoyo: true, repeat: 5, ease: "sine.inOut"}}, 0.9);
''')

# ---------------------------------------------------------------- 7 WARTEN (22.95–25.95)
dots2 = [(-100,-60),(100,-40),(-98,60),(100,80),(-40,-120),(45,-115),(-90,130),(92,140)]
dots2_svg = "".join(f'<circle class="warten-dot" cx="{x}" cy="{y}" r="8" fill="{GREEN}" opacity="0"/>' for x,y in dots2)
files["warten"] = scene("warten", 3.0, f'''
    <div class="full night"></div>
    <svg width="1080" height="1920" viewBox="0 0 1080 1920">
      <g transform="translate(330,800) scale(0.85)">{joint("warten", 0.8)}
        <g class="glow">{dots2_svg}</g>
        <circle id="warten-bub" cx="0" cy="-45" r="54" fill="{CORAL}"/>
      </g>
      {arrow("warten-a", 330, 470, 330, 330)}
      <g transform="translate(745,520)"><g id="warten-clock" opacity="0">
        <rect x="-20" y="-138" width="40" height="30" rx="8" fill="{WHITE}"/>
        <circle r="105" fill="{NIGHT}" stroke="{WHITE}" stroke-width="9"/>
        <g stroke="{WHITE}" stroke-width="6" stroke-linecap="round"><line x1="0" y1="-88" x2="0" y2="-72"/><line x1="88" y1="0" x2="72" y2="0"/><line x1="0" y1="88" x2="0" y2="72"/><line x1="-88" y1="0" x2="-72" y2="0"/></g>
        <path id="warten-arc" d="M0,-60 A60,60 0 0 1 60,0" fill="none" stroke="{GREEN}" stroke-width="14" pathLength="1" stroke-dasharray="1 2" stroke-dashoffset="1"/>
        <g id="warten-hand"><line x1="0" y1="0" x2="0" y2="-70" stroke="{WHITE}" stroke-width="8" stroke-linecap="round"/></g>
        <circle r="9" fill="{WHITE}"/>
      </g></g>
      <text id="warten-min" x="745" y="730" text-anchor="middle" class="mono" font-size="66" fill="{YELLOW}" opacity="0">~0 MIN</text>
      <g id="warten-no" opacity="0" stroke-linecap="round">
        <g stroke="{WHITE}" stroke-width="9"><line x1="690" y1="900" x2="650" y2="880"/><line x1="694" y1="930" x2="646" y2="932"/><line x1="690" y1="960" x2="652" y2="984"/></g>
        <circle cx="745" cy="930" r="70" fill="none" stroke="{WHITE}" stroke-width="9"/>
        <line x1="696" y1="979" x2="794" y2="881" stroke="{WHITE}" stroke-width="12"/>
        <text x="760" y="946" text-anchor="middle" class="mono" font-size="40" fill="{WHITE}">K!</text>
      </g>
    </svg>''', f'''
    tl.set("#warten-up", {{y: -60}}, 0); tl.set("#warten-low", {{y: 30}}, 0);
    tl.set("#warten-caps", {{scaleY: 1.3, transformOrigin: "50% 50%"}}, 0);
    // Blase schrumpft, Gas löst sich wieder
    tl.fromTo("#warten-bub", {{scale: 1, transformOrigin: "50% 50%"}}, {{scale: 0, duration: 1.6, ease: "power1.in"}}, 0.1);
    tl.fromTo(".warten-dot", {{opacity: 0, x: (i, el) => -parseFloat(el.getAttribute("cx")), y: (i, el) => -45 - parseFloat(el.getAttribute("cy"))}}, {{opacity: 1, x: 0, y: 0, duration: 1.4, ease: "power2.out", stagger: 0.08}}, 0.35);
    tl.to("#warten-up", {{y: 0, duration: 0.9, ease: "power2.inOut"}}, 0.4);
    tl.to("#warten-low", {{y: 0, duration: 0.9, ease: "power2.inOut"}}, 0.4);
    tl.to("#warten-caps", {{scaleY: 1, duration: 0.9, ease: "power2.inOut"}}, 0.4);
    // Stoppuhr
    {pop("#warten-clock", 0.15, 0.3, 0.5)}
    tl.fromTo("#warten-hand", {{rotation: 0, svgOrigin: "0 0"}}, {{rotation: 720, duration: 2.6, ease: "none"}}, 0.3);
    tl.to("#warten-arc", {{strokeDashoffset: 0, duration: 2.0, ease: "none"}}, 0.5);
    tl.fromTo("#warten-min", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: 0.2, ease: "power3.out"}}, 0.5);
    const mn = {{v: 0}}; const mnEl = document.querySelector("#warten-min");
    tl.fromTo(mn, {{v: 0}}, {{v: 20, duration: 0.6, ease: "power1.out", onUpdate: () => {{ mnEl.textContent = "~" + Math.round(mn.v) + " MIN"; }}}}, 1.85);
    tl.fromTo("#warten-min", {{scale: 1}}, {{scale: 1.08, transformOrigin: "50% 50%", duration: 0.12, yoyo: true, repeat: 1}}, 2.45);
    // nochmal ziehen -> kein Knack
    {draw_arrow("warten-a", 1.15)}
    tl.fromTo("#warten-up", {{y: 0}}, {{y: -14, duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut"}}, 1.4);
    {pop("#warten-no", 1.6, 0.3, 0.6)}
''')

# ---------------------------------------------------------------- 8 HÄNDE / 50 JAHRE (25.95–29.9)
LHX, RHX, HHY, HS = 270, 700, 820, 0.72
files["haende"] = scene("haende", 3.95, f'''
    <div class="full paper"></div>
    <svg width="1080" height="1920" viewBox="0 0 1080 1920">
      <g transform="translate({LHX},{HHY}) scale(-{HS},{HS})"><g id="haende-L">{hand("haendeL", line=CORAL)}</g></g>
      <g transform="translate({RHX},{HHY}) scale({HS})"><g id="haende-R">{hand("haendeR")}</g></g>
      <text id="haende-q" x="475" y="440" text-anchor="middle" class="bric" font-size="104" fill="{WHITE}" stroke="{INK}" stroke-width="18" paint-order="stroke fill" opacity="0">ARTHROSE?</text>
      <text id="haende-50" x="475" y="450" text-anchor="middle" class="mono" font-size="128" fill="{YELLOW}" stroke="{INK}" stroke-width="16" paint-order="stroke fill" opacity="0">0 JAHRE</text>
      <text id="haende-l1" x="{LHX-40}" y="1130" text-anchor="middle" class="mono" font-size="34" fill="{INK}" opacity="0">≥ 2× PRO TAG</text>
      <text id="haende-l2" x="{RHX-40}" y="1130" text-anchor="middle" class="mono" font-size="34" fill="{INK}" opacity="0">NIE</text>
    </svg>''', f'''
    {breathe("#haende-L", 0, 3.9, 1.015, 4)}
    {breathe("#haende-R", 0.2, 3.7, 1.015, 4)}
    // 26,5 s "Und Arthrose?"
    tl.fromTo("#haende-q", {{opacity: 0, scale: 0.6, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.2)"}}, 0.55);
    tl.to("#haende-q", {{opacity: 0, y: -30, duration: 0.2, ease: "power2.in"}}, 1.85);
    // 27,3 s Labels
    tl.fromTo("#haende-l1", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.25, ease: "power3.out"}}, 1.4);
    tl.fromTo("#haende-l2", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.25, ease: "power3.out"}}, 1.6);
    // 28,0 s Zähler 0 -> 50 JAHRE, linke Hand zuckt bei jedem Schritt
    tl.fromTo("#haende-50", {{opacity: 0, scale: 0.7, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: 0.2, ease: "back.out(1.2)"}}, 1.95);
    const yrs = {{v: 0}}; const yEl = document.querySelector("#haende-50");
    tl.fromTo(yrs, {{v: 0}}, {{v: 50, duration: 0.5, ease: "none", onUpdate: () => {{ yEl.textContent = Math.round(yrs.v) + " JAHRE"; }}}}, 2.0);
    for (let i = 0; i < 10; i++) {{
      tl.fromTo(".haendeL-idx", {{scaleY: 1, transformOrigin: "50% 90%"}}, {{scaleY: 0.9, duration: 0.025, yoyo: true, repeat: 1, ease: "none"}}, 2.0 + i * 0.05);
    }}
    tl.fromTo("#haende-50", {{scale: 1}}, {{scale: 1.06, duration: 0.12, yoyo: true, repeat: 1}}, 2.33);
    // 29,3 s "nur links": linke Hand hebt sich
    tl.fromTo("#haende-L", {{y: 0}}, {{y: -24, duration: 0.25, ease: "power3.out", yoyo: true, repeat: 1}}, 3.3);
''')

# ---------------------------------------------------------------- 9 ERGEBNIS (29.9–32.55)
check = lambda id_, x: f'<path id="{id_}" d="M{x-50},440 L{x-12},480 L{x+60},392" fill="none" stroke="{GREEN}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 2" stroke-dashoffset="1"/>'
knk = lambda x, s, m: "".join(f'<circle cx="{x + m*s*cx}" cy="{HHY + s*cy}" r="{s*22:.1f}" fill="none" stroke="{GREEN}" stroke-width="4"/>' for cx,cy in [(-119,-40),(-51,-40),(17,-40),(83,-40)])
files["ergebnis"] = scene("ergebnis", 2.65, f'''
    <div class="full paper"></div>
    <svg width="1080" height="1920" viewBox="0 0 1080 1920">
      <g transform="translate({LHX},{HHY}) scale(-{HS},{HS})">{hand("ergPL", line=CORAL)}</g>
      <g transform="translate({RHX},{HHY}) scale({HS})">{hand("ergPR")}</g>
      <text x="475" y="450" text-anchor="middle" class="mono" font-size="128" fill="{YELLOW}" stroke="{INK}" stroke-width="16" paint-order="stroke fill">50 JAHRE</text>
    </svg>
    <div id="erg-night" class="full night">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920">
        <g class="glow">
          <g transform="translate({LHX},{HHY}) scale(-{HS},{HS})">{hand("ergNL", line=GREEN, fill=NIGHT, sw=10)}</g>
          <g transform="translate({RHX},{HHY}) scale({HS})">{hand("ergNR", line=GREEN, fill=NIGHT, sw=10)}</g>
          {knk(LHX, HS, -1)}{knk(RHX, HS, 1)}
          {check("erg-c1", LHX-30)}{check("erg-c2", RHX-30)}
        </g>
        <g id="erg-src" opacity="0">
          <text x="475" y="1378" text-anchor="middle" font-family="InterSB" font-weight="600" font-size="28" fill="{FOG}">Unger 1998, Arthritis &amp; Rheumatism</text>
          <text x="475" y="1418" text-anchor="middle" font-family="InterSB" font-weight="600" font-size="28" fill="{FOG}">Ig-Nobelpreis Medizin 2009</text>
        </g>
      </svg>
    </div>
    <div id="erg-bar" class="scanbar"></div>''', f'''
    // schneller Mini-Scan (12 Frames)
    tl.fromTo("#erg-night", {{clipPath: "inset(0% 0% 100% 0%)"}}, {{clipPath: "inset(0% 0% 0% 0%)", duration: 0.4, ease: "power1.inOut"}}, 0.02);
    tl.fromTo("#erg-bar", {{y: 0, opacity: 1}}, {{y: 1934, duration: 0.4, ease: "power1.inOut"}}, 0.02);
    tl.set("#erg-bar", {{opacity: 0}}, 0.42);
    tl.to("#erg-c1", {{strokeDashoffset: 0, duration: 0.25, ease: "power2.out"}}, 0.85);
    tl.to("#erg-c2", {{strokeDashoffset: 0, duration: 0.25, ease: "power2.out"}}, 1.25);
    tl.fromTo("#erg-src", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.3}}, 0.6);
    {breathe(".ergNL-hand", 0.4, 2.2, 1.012, 2)}
    {breathe(".ergNR-hand", 0.5, 2.1, 1.012, 2)}
''')

# ---------------------------------------------------------------- 10 SCHLUSS / LOOP (32.4–34.6)
files["schluss"] = scene("schluss", 2.2, f'''
    <div id="schluss-wrap" class="full paper">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920">
        <g transform="translate({HX},{HY})">{hand("schluss")}</g>
      </svg>
    </div>''', f'''
    {wipe_in("schluss-wrap")}
    tl.fromTo(".schluss-hand", {{scale: 1.0, transformOrigin: "50% 50%"}}, {{scale: 1.012, duration: 0.7, ease: "sine.inOut", yoyo: true, repeat: 1}}, 0.2);
    // Zeigefinger beginnt sich zu biegen -> endet in der Pose von Frame 1
    tl.fromTo(".schluss-idx", {{scaleY: 1.0, transformOrigin: "50% 90%"}}, {{scaleY: 0.97, duration: 0.8, ease: "sine.in"}}, 1.4);
    // Daumen holt Schwung (sichtbar), landet exakt in Pose von Frame 1 (rotation 0)
    tl.fromTo(".schluss-thumb", {{rotation: 0, transformOrigin: "50% 100%"}}, {{rotation: -14, duration: 0.55, ease: "sine.inOut"}}, 1.0);
    tl.to(".schluss-thumb", {{rotation: 0, duration: 0.6, ease: "sine.in"}}, 1.58);
''')

for k, v in files.items():
    (C/f"{k}.html").write_text(v)

hosts = "\n".join(
  f'      <div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st}" data-duration="{d}" data-track-index="{1 if i%2==0 else 2}" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:{i+1}"></div>'
  for i,(sid,st,d) in enumerate(SCENES))
index = f'''<!doctype html>
<html lang="de" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* Folge 1 – Fingerknacken. Farben, Schriften, Safe Zones: bibel.md */
      :root {{ --papier: {PAPER}; --tinte: {INK}; --scan-nacht: {NIGHT}; --scan-gruen: {GREEN}; --koralle: {CORAL};
        --sonnengelb: {YELLOW}; --himmel: {SKY}; --nebel: {FOG};
        --safe-top: 250px; --safe-bottom: 1470px; --safe-left: 60px; --safe-right: 890px; --untertitel-grundlinie: 1280px; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: var(--papier); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="30" data-width="1080" data-height="1920">
{hosts}
      <div id="captions" class="clip" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DUR}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:50"></div>
      <audio id="mix" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{DUR}" data-track-index="4" data-volume="1"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, {DUR});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
(V/"index.html").write_text(index)
print("ok")
