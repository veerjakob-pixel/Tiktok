#!/usr/bin/env python3
"""Berechnet Wort-/Untertitel-Timing aus den einzelnen Piper-Sätzen.
Satzstart = timing.txt, Satzlänge = echte WAV-Länge (ffprobe),
Phrasengrenzen = längste Pausen im Satz (silencedetect), Wörter darin nach Buchstaben verteilt.
Schreibt video/compositions/captions.html und tts/captions.json."""
import json, re, subprocess, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
TTS = B / "tts"

# Untertitel-Häppchen: "|" trennt Phrasen (Pause in der Stimme), "/" trennt Häppchen, *x* = Sonnengelb,
# {anzeige=gesprochen} wenn Anzeige und Aussprache abweichen.
CHUNKS = {
 "s01": "Wenn du knackst, | bricht *nichts* – | da entsteht / eine *Gasblase*.",
 "s02": "Aber was / *knallt* dann?",
 "s03": "Schau mal / *rein*.",
 "s04": "Zwei *Knochen*, | dazwischen / eine Kapsel / voller / *Gelenkflüssigkeit* – | wie Öl / im *Scharnier*.",
 "s05": "Ziehst du / am Finger, | dehnt sich / die Kapsel – | und der *Druck* / darin *fällt*.",
 "s06": "Gelöstes *Gas* / bildet / blitzschnell / eine *Blase*.",
 "s07a": "*Knack!*",
 "s07b": "Forscher / haben das / *{2015=zweitausendfünfzehn}* / live im {MRT=EmErTe} / gefilmt.",
 "s08": "Welcher Moment / genau knallt, / ist noch / *umstritten*.",
 "s09": "Und nochmal / knacken? | Geht oft / erst nach / rund *{20=zwanzig}* *Minuten*.",
 "s10": "Und *Arthrose*? | Ein Arzt / knackte / *{50=fünfzig}* *Jahre* / lang / nur *links*.",
 "s11": "Ergebnis: | *keine* Arthrose – | in keiner *Hand*.",
 "s12": "Es bricht / eben *nichts*.",
}

def dur(p):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)]).strip())

def silences(p):
    out = subprocess.run(["ffmpeg","-v","info","-i",str(p),"-af","silencedetect=noise=-38dB:d=0.06","-f","null","-"],capture_output=True,text=True).stderr
    s = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
    e = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
    return list(zip(s, e))

def parse_word(tok):
    hl = tok.startswith("*")
    t = tok.replace("*", "")
    m = re.match(r"\{(.+?)=(.+?)\}(.*)", t)
    if m:
        disp, spoken = m.group(1) + m.group(3), m.group(2)
    else:
        disp, spoken = t, t
    weight = len(re.sub(r"[^A-Za-zÄÖÜäöüß0-9]", "", spoken)) + 1.2
    return {"text": disp, "hl": hl, "w": weight}

starts = dict(l.split() for l in (TTS/"timing.txt").read_text().split("\n") if l.strip())
groups = []
for sid, spec in CHUNKS.items():
    wav = TTS/"trim"/f"{sid}.wav"
    d = dur(wav); t0 = float(starts[sid])
    phrases = [p.strip() for p in spec.split("|")]
    k = len(phrases) - 1
    sil = sorted(silences(wav), key=lambda x: x[1]-x[0], reverse=True)[:k]
    sil = sorted(sil)
    bounds = []; a = 0.0
    for s, e in sil:
        bounds.append((a, s)); a = e
    bounds.append((a, d))
    for (pa, pb), ph in zip(bounds, phrases):
        chunks = [c.strip() for c in ph.split("/")]
        words = [[parse_word(w) for w in c.split()] for c in chunks]
        total = sum(w["w"] for c in words for w in c)
        cur = pa
        for c in words:
            cw = sum(w["w"] for w in c)
            cs, ce = cur, cur + (pb - pa) * cw / total
            cur = ce
            groups.append({"sid": sid, "start": round(t0+cs, 3), "end": round(t0+ce, 3),
                           "words": [{"text": w["text"], "hl": w["hl"]} for w in c]})
# Anzeige: Gruppe öffnet 0.04 s vor dem Wort, bleibt bis zur nächsten Gruppe (max. +0.45 s nach Wortende)
for i, g in enumerate(groups):
    g["show"] = round(max(0.1, g["start"] - 0.04), 3)
    nxt = groups[i+1]["start"] - 0.04 if i+1 < len(groups) else 99
    g["hide"] = round(min(nxt, g["end"] + 0.45), 3)
(TTS/"captions.json").write_text(json.dumps(groups, ensure_ascii=False, indent=1))

# HTML erzeugen
from PIL import ImageFont
FONT = B/"video"/"assets"/"fonts"/"BricolageGrotesque-800.ttf"
def fit(text, base=84, maxw=740):
    f = ImageFont.truetype(str(FONT), base)
    w = f.getlength(text)
    return base if w <= maxw else int(base*maxw/w)
items = []
for i, g in enumerate(groups):
    fs = fit(" ".join(w["text"] for w in g["words"]))
    spans = " ".join(f'<span class="w{" hl" if w["hl"] else ""}">{w["text"]}</span>' for w in g["words"])
    items.append(f'    <div id="cap-{i:02d}" class="cap" style="font-size:{fs}px" data-show="{g["show"]}" data-hide="{g["hide"]}"><div class="cap-in">{spans}</div></div>')
html = (B/"tools"/"captions.template.html").read_text().replace("<!--CAPS-->", "\n".join(items))
(B/"video"/"compositions"/"captions.html").write_text(html)
for g in groups:
    print(f'{g["show"]:6.2f}-{g["hide"]:6.2f}  ' + " ".join(w["text"] for w in g["words"]))
