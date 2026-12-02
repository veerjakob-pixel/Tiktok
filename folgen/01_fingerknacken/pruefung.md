# Folge 1 – Prüfbericht (Qualitätsprüfung)

Stand: 02.12.2026 · Maßstab: `bibel.md`, `skript.md` · geprüft: `folge01.mp4` (1080×1920, 30 fps, 34,6 s, H.264/AAC 48 kHz)

**Methode:** Einzelbilder alle 0,5 s (0–3 s), danach jede Sekunde, plus Stichproben an kritischen Stellen (0,2–1,2 s, 5,17–5,7 s, 12,6–13,7 s, 16,3–17,0 s, 21–22,5 s, 32,8–34,55 s), alle angesehen. Ton mit lokalem Whisper (whisper.cpp, Modell `small`, über `hyperframes transcribe`) transkribiert; Untertitel-Zeiten zusätzlich gegen die Sprechpausen der Stimme (`silencedetect` auf `tts/voice_raw.wav`) geprüft. Lautheit mit `ebur128`. `hyperframes check`: 0 Fehler.

Runden: **Runde 1** = Ausgangsvideo → Mängelliste. **Runde 2** = Fixes 1–6 gerendert und erneut komplett geprüft (alle Bilder). **Runde 3** nicht nötig.

## Urteil je Prüfpunkt (nach Runde 2)

| Prüfpunkt | Urteil | Kurz |
|---|---|---|
| (a) Hook in 2 s | **bestanden** | Frame 1 = Hand in Bewegung, bei 0,6 s „KNACK!“ + Knack-Sound, 1,0–2,4 s Knochen wird durchgestrichen („bricht nichts“), 2,0 s Koralle-Blase. Rätsel „was knallt dann?“ offen. |
| (b) Text lesbar | **bestanden** | Untertitel 84 px, Kontur auf Papier, Weiß auf Scan-Nacht, 1–3 Wörter, kürzeste Gruppe 0,24 s („lang“, 1 Wort); nichts abgeschnitten; alle Texte in x 60–890 / y 250–1470. |
| (c) keine leeren/stehenden Bilder > 1,5 s, keine Lücken | **bestanden** | Kein schwarzes/leeres Bild; Schluss bewegt sich jetzt bis 34,6 s. Untertitel-Lücken nur 5,72–5,86 und 26,38–26,46 s (bewusste Pausen). Keine Überlappungen. |
| (d) roter Faden / 14-Jährige | **bestanden** | Außen → Scan in dieselbe Hand → Gelenk → Zug → Druck ↓ → Blase → Knack → Beweis → Streit → Wartezeit → Arthrose-Mythos → Schleife. Jedes Bild passt zum Satz. |
| (e) Fakten | **bestanden** | 2015 MRT, ~20 min, 50 Jahre, ≥ 2×/Tag, nur links, keine Arthrose in keiner Hand, Unger 1998 / Ig-Nobel 2009 – alles wie Faktencheck Skript. |
| (f) Ton | **bestanden** | −14,0 LUFS, True Peak −1,2 dBFS, kein Clipping im Endmix. Bass-Schlag bei „50 Jahre“ war lauter als die Stimme → leiser gemacht. |

Untertitel-Timing: Gruppen starten im Mittel 0,04 s vor dem Wort (gemessen an den Sprechpausen, z. B. „bricht“ 0,95 vs. 0,99 s; „Und Arthrose?“ 26,46 vs. 26,52 s). Whisper-Wortzeiten liegen ab ca. 20 s bis 0,4 s zu früh – das ist bekannte Ungenauigkeit von whisper.cpp, nicht der Untertitel (Pausen-Messung stimmt).

## Mängel

| Zeit | Problem | Schwere | Fix | Status |
|---|---|---|---|---|
| 0,0–1,0 s | Hook ohne Ton schwach: Daumen knickt nur leicht, das Knacken selbst ist im Bild kaum zu sehen. | mittel | Lautwort „KNACK!“ (Bricolage 96 px, Sonnengelb, Tinte-Kontur) ploppt bei 0,58 s am Knöchel auf, verschwindet 1,75 s. | behoben (R2) |
| 1,0–2,4 s | Knochen-Icon + Koralle-X ragten in die rechte UI-Leiste (x bis ca. 930 > 890). | mittel | Icon und X 25–30 px nach links (rechter Rand jetzt ≤ 880). | behoben (R2) |
| 5,0–5,5 s | Scan: oberhalb des Balkens verschwand die Hand komplett in leerer Nacht – wirkt wie Vorhang, nicht wie Röntgenblick; Scan-Moment taugte nicht als Thumbnail. | mittel | Röntgen-Hand: gleiche Hand als Scan-Grün-Kontur auf Scan-Nacht, Koralle-Punkt am Gelenk bleibt sichtbar; blendet bei 5,6 s aus, wenn der Querschnitt groß wird. | behoben (R2) |
| 12,6–13,8 s | Druck-Anzeige klein (Ø ca. 180 px), Absinken der Nadel schwer zu erkennen. | mittel | Anzeige ×1,35, Label „DRUCK ↓“ 54 px. | behoben (R2) |
| 20,45–22,95 s | „ZERFALLEN“-Blase im Standbild identisch mit „ENTSTEHEN“ (Quetsch-Animation endete wieder rund) → Unterschied nicht verständlich. | mittel | Rechte Blase dauerhaft eingedrückt + drei kleine Splitter, Quetsch-Animation endet gequetscht. | behoben (R2) |
| 33,0–34,6 s | Schluss: Hand ~1,6 s praktisch unbewegt (nur 1 % Atmen), letzte 0,5 s auch ohne Untertitel → Stillstand > 1,5 s. | mittel | Daumen holt sichtbar Schwung (−14°) und landet genau in der Pose von Frame 1 → Bewegung bis zum Ende, Loop bleibt nahtlos. | behoben (R2) |
| 28,3 s | Bass-Schlag (Aha) −8 dB lauter als die Stimme bei „50 Jahre“ (Bibel 7.7: Effekte nie lauter als Stimme). | mittel | auf −13 dB gesenkt (`tools/mix_audio.py`). | behoben (R2) |
| 17,8–18,3 s | Jahreszahl zählt hoch und zeigt kurz „2011“, während der Untertitel schon „2015“ zeigt. | leicht | Zählen um 0,2 s früher beenden oder erst nach dem Wort starten. | offen |
| 27,9–28,6 s | „50 JAHRE“-Zähler hinkt der Stimme nach (zeigt „35“, während „50 Jahre“ gesprochen wird). | leicht | Zählung ca. 0,3 s früher starten. | offen |
| 23,0–24,0 s | „~0 MIN“ wirkt seltsam (Tilde vor 0). | leicht | Start bei „0 MIN“ ohne Tilde, Tilde erst ab 1. | offen |
| 6–26 s | Untertitel auf Scan-Nacht ohne Tinte-Kontur (Bibel 7.4 verlangt Kontur immer). Lesbarkeit trotzdem gut (Weiß auf Nachtblau). | leicht | Bibel-Ausnahme dokumentieren oder Kontur ergänzen. | offen |
| 10,5 s / 15 s | Piper spricht „Ziehst“ evtl. wie „siehst“, „blitzschnell“ undeutlich (Whisper hört „siehst du“, „bitte schnell“). Nicht abgehört – nur aus Transkript geschlossen. | leicht | Probehören; ggf. Schreibweise in `tts/saetze.txt` anpassen („Zieeehst“/„blitz-schnell“) und Stimme neu erzeugen. | offen |
| 16,55–20,45 s | MRT-Icon (Ring + Liege) ist abstrakt; ohne Untertitel „live im MRT“ schwer erkennbar. | leicht | kleines Label „MRT“ am Ring. | offen |
| 31–32,5 s | Quellen-Zeile (Inter 28 px, Nebel auf Nacht) sehr klein – auf dem Handy kaum lesbar. Bewusst Nebeninfo. | leicht | ggf. 32 px. | offen |
| ganze Folge | Keine Musik (kein lizenzfreier Track vorhanden), Bibel 6/7.7 sieht leise Musik vor. | leicht | lizenzfreien Track (YouTube-Audio-Mediathek) bei −24 dB unter der Stimme einmischen. | offen |
| Hook / diverse | `hyperframes check` meldet 7× „outside_safe_zone“ (strengeres HyperFrames-Raster, z. B. „≥ 2× PRO TAG“ links, Labels rechts). Nach Bibel-Raster (x 60–890) alles drin. | Info | – | akzeptiert |

## Thumbnail

- `thumbnail.jpg` – 1080×1920, Frame bei **5,27 s**: oben Röntgen-Hand (Scan-Grün auf Scan-Nacht) mit Koralle am Fingergrundgelenk, Scan-Balken bei y ≈ 1190, unten Papier-Hand, ein Wort Text („rein.“). Entspricht Bibel 9 (mit Scan-Richtungs-Entscheidung).
- Einschränkung: Koralle-Teil ist im Bild eher klein (Bibel 9: „groß in der Mitte“).
- Keine 16:9-Variante: Bibel 9 sieht sie nicht vor (Shorts nutzen ein Standbild aus dem Video).

## Scan-Balken-Entscheidung

Bibel 7.6 (oben → unten) bleibt gültig. Bibel 9 wurde angepasst: Im Thumbnail-Moment ist **oben** schon innen, **unten** noch Papier; die Innenseite zeigt die Kontur desselben Objekts in Scan-Grün. Dokumentiert in `bibel.md`, Abschnitt 9 (und Hinweis in 7.6, Checkliste).
