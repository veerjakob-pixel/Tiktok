# Folge 1 – Bau-Notiz (Variante A, mit Sprecher)

Ergebnis: `folge01.mp4` – 1080×1920, 30 fps, H.264 + AAC 48 kHz, 34,6 s, −14,0 LUFS (True Peak ca. −1,2 dBFS).

## Werkzeuge (alle kostenlos)
- **HyperFrames 0.10.10** (HTML/GSAP → MP4), Projekt in `video/`. CLI über den Skill-Launcher:
  `node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs <befehl>` (Skills: `npx hyperframes skills update`).
- **Piper TTS 1.8** (`pip install piper-tts`), Stimme **de_DE-thorsten-high** (huggingface.co/rhasspy/piper-voices),
  `--length-scale 0.9`. Modell liegt in `tts/voices/` (nicht im Git).
- **ffmpeg** für Stille-Schnitt, Effekte, Mix und Loudnorm (2-Pass, −14 LUFS).
- **Schriften** (Google Fonts, OFL) lokal in `video/assets/fonts/`: Bricolage Grotesque 800, JetBrains Mono 700, Inter 600.
- **Sounds:** Knack, Scan-Swiip, Plopp, Druck-„Wuuu“, Zischen, Ticken, Dumpf-Klick = mit ffmpeg synthetisiert.
  Whoosh, Pop, Click-soft, Ping, Bass-Impact = Pixabay-Dateien aus dem HyperFrames-Skill
  (`~/.claude/skills/media-use/audio/assets/sfx`, Pixabay Content License, frei kommerziell nutzbar).
  **Keine Musik** (kein lizenzfreier Track vorhanden).

## Dateien
- `tts/saetze.txt` – Sprechtext je Satz (Zahlen ausgeschrieben, „MRT“ als „Em Er Te“).
- `tts/timing.txt` – Startzeit jedes Satzes im Video (Szenen sind darauf abgestimmt).
- `tools/captions.py` – Untertitel-Timing aus echter WAV-Länge + Pausen (silencedetect) → `video/compositions/captions.html`.
- `tools/mix_audio.py` – Effekte synthetisieren, mit Stimme mischen, −14 LUFS → `video/assets/audio/mix.wav`.
- `tools/build_scenes.py` – alle Szenen (SVG-Grafiken, Animationen) → `video/index.html`, `video/compositions/*.html`.
  Achtung: Änderungen an den Szenen-Dateien von Hand werden beim nächsten Lauf überschrieben – im Skript ändern.

## Neu rendern (im Ordner `folgen/01_fingerknacken`)
```bash
# 1. Stimme (nur wenn Text/Tempo geändert)
mkdir -p tts/raw tts/trim
while IFS='|' read id txt; do echo "$txt" | python -m piper -m tts/voices/de_DE-thorsten-high.onnx --length-scale 0.9 -f tts/raw/$id.wav; done < tts/saetze.txt
for f in tts/raw/*.wav; do ffmpeg -v error -y -i $f -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse" -ar 48000 tts/trim/$(basename $f); done
# Längen prüfen und ggf. tts/timing.txt anpassen:
for f in tts/trim/*.wav; do echo $f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); done
# voice_raw.wav (alle Sätze an ihren Zeitpunkten) bauen: siehe Befehl in tools/mix_audio.py-Kommentar unten*
# 2. Untertitel, Szenen, Mix
python3 tools/captions.py && python3 tools/build_scenes.py && python3 tools/mix_audio.py
# 3. Prüfen + Rendern
cd video
node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs check
node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render --quality high --fps 30 --output renders/raw.mp4
cd ..
ffmpeg -y -i video/renders/raw.mp4 -i video/assets/audio/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest folge01.mp4
```
\* `tts/voice_raw.wav` = alle `tts/trim/*.wav` mit `adelay` an den Zeiten aus `tts/timing.txt`, gemischt (`amix normalize=0`), Länge 34,6 s:
```bash
cd tts; inputs=""; filt=""; i=0
while read id t; do inputs="$inputs -i trim/$id.wav"; ms=$(python3 -c "print(int(round($t*1000)))"); filt="$filt[$i:a]adelay=${ms}|${ms}[a$i];"; i=$((i+1)); done < timing.txt
mix=""; for j in $(seq 0 $((i-1))); do mix="$mix[a$j]"; done
ffmpeg -y $inputs -filter_complex "${filt}${mix}amix=inputs=$i:normalize=0,apad=whole_dur=34.6,atrim=0:34.6[out]" -map "[out]" -ac 1 -ar 48000 voice_raw.wav; cd ..
```
Vorschau im Browser: `cd video && node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs preview --background`.

## Bekannte Abweichungen / offen
- Scan-Balken fährt nach Bibel 7.6 von oben nach unten; im Scan-Moment ist **oben** innen, unten Papier – Bibel 9 ist
  seit 02.12.2026 daran angepasst. Thumbnail: `thumbnail.jpg` = Frame bei 5,27 s. Prüfbericht: `pruefung.md`.
- `hyperframes check` warnt bei einigen Labels/Untertiteln „outside_safe_zone“ – HyperFrames rechnet strenger
  (y 288–1248, rechts ab y 840 nur bis x 780). Gebaut ist nach Bibel (x 60–890, y 250–1470, Untertitel-Grundlinie ~1280).
- Keine Musik; Mini-Wasserzeichen weggelassen (Kanalname noch offen).
- Beschreibung: „Stimme: KI-generiert. Animation: eigene Produktion.“ (Bibel 11).
