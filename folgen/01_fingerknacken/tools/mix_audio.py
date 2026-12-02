#!/usr/bin/env python3
"""Synthetisiert die Soundeffekte (ffmpeg, keine Lizenz nötig), legt sie mit den
Piper-Sätzen an die Zeitpunkte und normalisiert den Mix auf ca. -14 LUFS.
Ergebnis: video/assets/audio/mix.wav (48 kHz Stereo)."""
import subprocess, pathlib, json, re
B = pathlib.Path(__file__).resolve().parent.parent
T = B/"tts"; SFX = T/"sfx"; SFX.mkdir(exist_ok=True)
PIX = pathlib.Path.home()/".claude/skills/media-use/audio/assets/sfx"   # Pixabay Content License
LEN = 34.6

def run(*a): subprocess.run(a, check=True)
def synth(name, expr, d, af="anull"):
    run("ffmpeg","-v","error","-y","-f","lavfi","-i",f"aevalsrc='{expr}':s=48000:d={d}","-af",af+",aformat=channel_layouts=mono",str(SFX/f"{name}.wav"))

synth("knack", "(random(0)*2-1)*(exp(-t*130)+0.8*exp(-(t-0.016)*160)*gt(t,0.016))+0.55*sin(2*PI*150*t)*exp(-t*38)", 0.25, "highpass=f=180,lowpass=f=7000")
synth("knack_klein", "(random(1)*2-1)*exp(-t*220)+0.3*sin(2*PI*220*t)*exp(-t*60)", 0.08, "highpass=f=400,lowpass=f=6000")
synth("scan", "0.55*sin(2*PI*(500*t+2600*t*t))*sin(PI*t/0.48)+0.18*(random(2)*2-1)*sin(PI*t/0.48)", 0.48, "highpass=f=300")
synth("plopp", "0.8*sin(2*PI*(650*t-1800*t*t))*exp(-t*22)*min(1\\,t*500)", 0.16)
synth("wuuu", "0.6*sin(2*PI*(380*t-230*t*t))*sin(PI*t/0.65)", 0.65)
synth("zisch", "(random(3)*2-1)*pow(t/2.2\\,1.6)", 2.25, "highpass=f=2500,lowpass=f=9000")
synth("tick", "(random(4)*2-1)*exp(-t*350)", 0.04, "bandpass=f=3200:w=1500")
synth("dumpf", "0.9*sin(2*PI*(110*t-60*t*t))*exp(-t*14)*min(1\\,t*300)", 0.35)

# (Zeit s, Datei, Lautstärke dB)
EV = [
 (0.58,"knack",-6),(0.95,"pix:pop",-14),(1.25,"pix:click-soft",-12),(2.0,"plopp",-8),
 (2.82,"pix:whoosh-short",-12),(5.0,"scan",-7),
 (6.1,"pix:click-soft",-14),(6.25,"pix:click-soft",-14),(7.35,"pix:whoosh-short",-15),(7.7,"pix:click-soft",-14),
 (8.4,"pix:click-soft",-14),(9.35,"pix:pop",-16),
 (10.25,"pix:whoosh",-13),(10.6,"pix:whoosh-short",-15),(12.85,"wuuu",-12),
 (13.95,"zisch",-14),(16.18,"knack",0),(16.55,"pix:whoosh",-14),(17.75,"pix:ping",-16),
 (18.55,"pix:click-soft",-14),(18.9,"pix:click-soft",-14),(19.25,"pix:click-soft",-14),
 (21.2,"pix:pop",-14),
 (23.4,"tick",-16),(23.9,"tick",-16),(24.4,"tick",-16),(24.9,"tick",-16),(25.4,"tick",-16),
 (24.6,"dumpf",-10),
 (28.28,"pix:impact-bass-1",-13),
 (29.92,"scan",-10),(30.8,"pix:pop",-12),(31.15,"pix:pop",-12),(32.4,"pix:whoosh",-14),
]
for i in range(10):
    EV.append((27.95+i*0.05,"knack_klein",-14))

inputs = ["-i", str(T/"voice_raw.wav")]
filt = ["[0:a]aformat=sample_rates=48000:channel_layouts=mono[v0]"]
labels = ["[v0]"]
for i,(t,f,db) in enumerate(EV, start=1):
    p = PIX/(f[4:]+".mp3") if f.startswith("pix:") else SFX/(f+".wav")
    inputs += ["-i", str(p)]
    ms = int(round(t*1000))
    filt.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=mono,volume={db}dB,adelay={ms}:all=1[e{i}]")
    labels.append(f"[e{i}]")
filt.append("".join(labels)+f"amix=inputs={len(labels)}:normalize=0:dropout_transition=0,apad=whole_dur={LEN},atrim=0:{LEN}[m]")
pre = T/"mix_pre.wav"
run("ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(filt),"-map","[m]","-ac","2","-ar","48000",str(pre))
# 2-Pass loudnorm auf -14 LUFS
o = subprocess.run(["ffmpeg","-hide_banner","-i",str(pre),"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j = json.loads(o[o.rindex("{"):])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
      f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
out = B/"video"/"assets"/"audio"/"mix.wav"
run("ffmpeg","-v","error","-y","-i",str(pre),"-af",af,"-ar","48000",str(out))
print("ok", out)
