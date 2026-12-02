# Kanal-Bibel: Erklär-Shorts „Wie funktioniert das?“

Stand: 02.12.2026. Grundlage: `analyse.md` (Analyse von @zackdfilms).
Diese Bibel gilt für **jede** Folge. Wenn etwas hier nicht passt, wird zuerst die Bibel geändert, dann die Folge.

**Grundsatz:** Wir übernehmen die **Muster** des Vorbilds (mitten rein, ein Ding pro Video, Unsichtbares sichtbar machen, hohes Tempo). Wir übernehmen **keine** Themen, Geschichten, Titel, Figuren oder Bilder von Zack D. Films. Vor jeder Folge kurz prüfen, ob das Vorbild genau dieses Thema schon gemacht hat. Wenn ja: anderes Thema oder klar eigener Blickwinkel.

---

## 1. Kanal-Idee & Arbeitsname

**Idee in einem Satz:** Wir schneiden Alltagsdinge und den eigenen Körper in 30 Sekunden auf und zeigen, was innen passiert – flach, klar, mit „Röntgenblick“.

**Für wen:** Neugierige ab ca. 13 Jahren, die beim Scrollen kurz etwas lernen wollen. Kein Vorwissen nötig.

**Themen-Felder (nach Stärke aus der Analyse):**
1. Dein Körper (Knacken, Schluckauf, Gänsehaut …) – betrifft jeden direkt.
2. Alltagsdinge (Schloss, Gurt, Popcorn …) – „hab ich schon tausendmal gesehen, aber nie verstanden“.
3. Verblüffende Mechanismen / Technik mit Gefahr (Airbag, Flugzeug) – Spannung + Aha.
4. Erfindungen & Tricks – nur, wenn der Mechanismus im Mittelpunkt steht.
Abstrakte Themen (Wirtschaft, Fachmedizin, Geschichte ohne Mechanismus) meiden – die liefen beim Vorbild am schwächsten (analyse.md, 2.7).

**Arbeitsnamen (Vorschläge):**

| Name | Warum | Risiko |
|---|---|---|
| **Innenleben** (Empfehlung) | Sagt genau, was wir zeigen: das Innere der Dinge. Kurz, deutsch, merkbar. | Wort ist allgemein → Handle evtl. belegt (z. B. `@innenleben.erklaert`). |
| **Schnittbild** | Passt zum Look (Querschnitt). Klingt nach Technik-Zeichnung. | Etwas nüchtern. |
| **Warumdas** | Locker, Frage-Gefühl, gut als Handle. | Weniger eigen, passt auch zu anderen Kanälen. |

Vor der Entscheidung prüfen: Handle auf YouTube und TikTok frei? Gleichnamige Marke im Register (DPMA, kostenlose Suche)? Domain optional.

**Offene Entscheidung für dich: Sprache.** Wir planen auf **Deutsch**. Englisch hätte deutlich mehr mögliche Zuschauer (größerer Markt, höhere Werbeeinnahmen pro Aufruf in vielen Ländern), aber mehr Konkurrenz. Weil die Grafiken kaum Text brauchen, ist ein späterer englischer Zweitkanal mit denselben Animationen und neuem Sprechertext machbar – dann aber jede Fassung als eigene, sauber angepasste Folge (siehe Monetarisierung).

---

## 2. Format

| Punkt | Wert |
|---|---|
| Seitenverhältnis | 9:16 Hochformat |
| Auflösung | **1080 × 1920 px** |
| Bildrate | **30 fps** (Standard). 60 fps nur, wenn eine Folge viel schnelle Bewegung hat – dann für die ganze Folge. |
| Länge | **25–40 s** für Erklärungen. Zielwert **32–36 s**. Bis 50 s nur, wenn es eine echte Wendung gibt (analyse.md, 2.3 und Regel 6). |
| Export | MP4, H.264, Ton AAC 48 kHz, Lautheit ca. −14 LUFS |
| Produktion | HyperFrames: HTML/CSS/JS-Animation, gerendert zu MP4 |
| Upload-Takt | Start: **1 Folge pro Tag** (analyse.md, Regel 7). Lieber 4 gute pro Woche als 7 schwache. |

### Safe Zones (Shorts- und TikTok-Oberfläche)

Die App legt Buttons und Text über das Video. Dort darf nichts Wichtiges stehen.

```
 0 ┌──────────────────────────────┐
   │  OBEN: 0–250 px  frei lassen │  (Suche, Kamera-Icon, Status-Leiste)
250├──────────────────────┬───────┤
   │                      │RECHTS │
   │   SICHERE ZONE       │ 190px │  (Like, Kommentar, Teilen, Abo)
   │   x 60 – 890         │ frei  │
   │   y 250 – 1470       │       │
   │                      │       │
1470├─────────────────────┴───────┤
   │ UNTEN: 1470–1920 frei lassen │  (Titel, Kanalname, Musik, Fortschritt)
1920└──────────────────────────────┘
```

- **Hauptobjekt** (das, worum es geht): Mitte bei ca. x 475, y 800.
- **Untertitel:** Grundlinie bei **y ≈ 1280**, nie tiefer als y 1400.
- **Links** 60 px Rand halten.
- Das sind Richtwerte. Vor der ersten Folge ein Test-Video mit Gitter hochladen (privat) und auf zwei Handys prüfen. Die Werte als feste CSS-Variablen in der Vorlage speichern.

---

## 3. Hook-Regeln (erste 2 Sekunden)

Aus der Analyse (2.1): kein Intro, kein „Hey Leute“, Satz 1 steckt schon mitten im Thema, Bild zeigt sofort eine Aktion, oft mit „du/dein“.

**Regeln:**
1. **Frame 1 ist schon Inhalt.** Kein Logo, kein Kanalname, kein schwarzer Anfang. Das Objekt ist sichtbar und bewegt sich bereits.
2. **Satz 1 ist eine überraschende Behauptung** in max. 12 Wörtern.
3. **„Du/dein“ wenn möglich.** Der Zuschauer soll denken: Das betrifft mich.
4. **Ein offenes Rätsel.** Der Hook verspricht eine Auflösung, die erst später kommt.
5. **Bild und Satz sagen dasselbe.** Wer ohne Ton schaut, versteht den Hook über Bild + Untertitel.
6. **Keine Frage, die man mit „Nein“ beantworten kann** („Weißt du, wie …?“ → „Nö.“ → weg).

**Formeln mit Beispielen (eigene Themen):**

| Formel | Beispiel |
|---|---|
| **Falsche Annahme kippen:** „Dein [X] macht nicht [das, was du denkst] – sondern [Überraschung].“ | „Deine Finger schrumpeln nicht, weil sie Wasser aufsaugen.“ |
| **Gerade jetzt in dir:** „In deinem [Körperteil] passiert gerade [Unerwartetes].“ | „Wenn du mit den Fingern knackst, entsteht da drin eine Gasblase.“ |
| **Kleines Ding, große Folge:** „Ein [kleines Detail] kann [Dramatisches].“ | „Eine eckige Öffnung kann ein ganzes Flugzeug zerreißen.“ |
| **Geschwindigkeit/Zahl als Schock:** „[X] schafft [Unglaubliches] in [Zeit].“ | „Ein Airbag ist voll, bevor du blinzeln kannst.“ |
| **Versteckter Mechanismus:** „In [Alltagsding] sitzt [überraschendes Teil].“ | „In deinem Sicherheitsgurt rollt eine kleine Kugel.“ |
| **Vergleich, der hängen bleibt:** „[Alltagsding] ist eigentlich [anderes Ding].“ | „Jedes Popcorn-Korn ist ein kleiner Dampfkochtopf.“ |

Jede Zahl im Hook muss besonders sicher belegt sein (siehe Faktencheck).

---

## 4. Aufbau (Sekunden-Raster)

Muster aus der Analyse (2.2): *Situation in 1 Satz → Schritt für Schritt → Überraschung → kurzer Schluss, kein Abo-Aufruf.*

Raster für eine **34-Sekunden-Folge**:

| Sekunde | Teil | Was passiert | Bild |
|---|---|---|---|
| 0–2 | **Hook** | Überraschende Behauptung | Objekt sofort in Aktion |
| 2–5 | **Kernfrage** | „Aber warum?“ / „Was passiert da?“ in eigenen Worten | Objekt wird groß, Fragezeichen- oder Lupen-Moment |
| 5–7 | **Der Scan** (unser Markenzeichen) | Wir gehen rein | Scan-Balken fährt über das Objekt, dahinter Innenansicht |
| 7–25 | **Ablauf in 3–4 Schritten** | Je Schritt 4–6 s, ein Gedanke pro Schritt | Querschnitt, Pfeile, Zahlen, Zoom auf das aktive Teil |
| 25–31 | **Aha / Wendung** | Überraschender Fakt, Mythos-Auflösung oder Folge für dich | Szenenwechsel, oft zurück nach außen |
| 31–34 | **Schluss** | Ein kurzer Satz, der den Hook aufgreift | Letztes Bild passt zum ersten → Video läuft sauber in Schleife |

Regeln:
- **Kein** „Abonniere!“, kein Outro, kein Logo am Ende. Ein Mini-Wasserzeichen (Kanalname klein, 30 % Deckkraft) ist erlaubt, aber nur in der sicheren Zone.
- **Klares Ende** statt Cliffhanger („Teil 2“ nur in Ausnahmen).
- Jede Folge beantwortet **genau eine** Frage.

---

## 5. Tempo

| Punkt | Regel |
|---|---|
| Bildwechsel | **Alle 1–1,5 s** passiert etwas Neues: neues Element, Zoom, Pfeil, Farbwechsel. Beim Vorbild ca. 1 Schnitt pro Sekunde (analyse.md, 2.3). |
| Szenenwechsel | **Alle 3–5 s** ein echter Wechsel (neuer Hintergrund, neue Ansicht). |
| Stillstand | Nie länger als **1,5 s** ohne Bewegung. |
| Sprechtempo (Variante A) | **140–160 Wörter/Minute.** Deutsch hat längere Wörter als Englisch, darum etwas unter den geschätzten 150–180 des Vorbilds. → Eine 34-s-Folge hat ca. **80–90 Wörter** Sprechtext. |
| Wörter pro Untertitel (Variante A) | **1–3 Wörter** gleichzeitig, wechselt im Takt der Stimme. |
| Wörter pro Einblendung (Variante B, nur Text) | **2–5 Wörter** pro Karte, mind. **0,35 s pro Wort** + 0,3 s Puffer. Eine 34-s-Folge hat damit nur ca. **55–65 Wörter** – also kürzer schreiben. |
| Pausen | Keine Atempausen > 0,3 s in der Stimme. Ausnahme: eine bewusste Pause (0,5 s) direkt vor dem Aha. |

---

## 6. Stimme: zwei Varianten

Die Entscheidung ist offen. Jede Folge wird so geschrieben, dass beide Varianten gehen.

**Variante A – Sprecher**
- Eigene Stimme (am besten: wirkt echt, keine Kennzeichnung nötig) oder KI-Stimme (z. B. Piper, wie im bisherigen Projekt).
- Ton: wie ein Freund, der etwas Cooles erzählt. Kein Lehrer-Ton, kein Radio-Ton.
- Untertitel 1–3 Wörter, Wort-genau zur Stimme getimt.
- Musik leise darunter (ca. −24 dB unter der Stimme).

**Variante B – Text im Bild (ohne Sprecher)**
- Der Text **ist** die Erzählung. Er steht größer (siehe Untertitel-Stil) und etwas höher (Grundlinie y ≈ 1180).
- Musik und Soundeffekte tragen das Tempo – lauter als in Variante A.
- Sätze kürzer, Fakten stärker über Bild erzählen (Zahl groß im Bild statt im Satz).

**Skript-Format (für beide gleich):** Jede Zeile = ein Bild-Moment.
```
[0.0] HOOK  | Sprechtext: „…“ | Text-Karte (B): „…“ | Bild: …
```

---

## 7. Look

### 7.1 Idee: „Papier und Scan“

Das Vorbild arbeitet mit hellem Türkis und realistischem 3D. Wir machen das **Gegenteil in der Technik, aber dieselbe Wirkung**:
- **Außen** (der normale Blick): flache Vektor-Grafik auf warmem, hellem **Papier-Hintergrund**.
- **Innen** (der Röntgenblick): Ein **Scan-Balken** fährt über das Objekt. Dahinter wird alles **dunkel-nachtblau**, und das Innere erscheint als **leuchtend grüne Linien-Zeichnung** – wie ein Röntgen- oder Bauplan-Bild.
- Das **eine wichtige Teil** (Gasblase, Stift im Schloss, Kugel im Gurt) ist immer **Signal-Koralle**. So weiß das Auge sofort, wohin es schauen muss.

Dieser Wechsel hell → Scan → dunkel ist unser Markenzeichen. Er kommt in **jeder** Folge vor (Sekunde ca. 5–7).

### 7.2 Farbpalette

| Name | Hex | Wofür |
|---|---|---|
| Papier | `#F5F0E6` | Hintergrund „außen“ |
| Tinte | `#1A1D33` | Konturen, Text auf hellem Grund |
| Scan-Nacht | `#0F1430` | Hintergrund „innen“ (nach dem Scan) |
| Scan-Grün | `#B8F135` | Röntgen-Linien, Scan-Balken, Innen-Konturen |
| Signal-Koralle | `#FF4F2E` | Das eine wichtige Objekt, Pfeile, Gefahr |
| Sonnengelb | `#FFC83D` | Zahlen, hervorgehobenes Wort im Untertitel |
| Himmel | `#7FB2FF` | Luft, Wasser, Gas, kühle Dinge |
| Nebel | `#8A8FB0` | Nebensachen, Hilfslinien, Beschriftungen zweiter Ordnung |
| Weiß | `#FFFFFF` | Untertitel, Flächen auf Scan-Nacht |

Regeln:
- Pro Bild **höchstens 4 Farben** gleichzeitig (plus Hintergrund).
- **Koralle nur für das Wichtigste.** Wenn alles Koralle ist, ist nichts wichtig.
- Keine Verläufe, außer dem Leucht-Schein (Glow) von Scan-Grün.
- Kein Türkis/Hellblau als Haupt-Hintergrund (das ist die Farbwelt des Vorbilds).

### 7.3 Schriften (alle Google Fonts, frei nutzbar, OFL)

| Schrift | Schnitt | Wofür |
|---|---|---|
| **Bricolage Grotesque** | ExtraBold 800 | Untertitel, Hook-Text, große Wörter |
| **JetBrains Mono** | Bold 700 | Zahlen, Messwerte, Beschriftungen im Querschnitt („0,03 s“, „180 °C“) – wirkt wie ein Messgerät |
| **Inter** | SemiBold 600 | Kleiner Text, Quellen-Einblendung |

Alle drei können ä, ö, ü, ß. Schriften **lokal** in den Projektordner legen (nicht aus dem Netz laden), damit das Rendern immer gleich aussieht.

### 7.4 Untertitel-Stil

- Bricolage Grotesque 800, **Weiß**, Größe **84 px** (Variante A) bzw. **96 px** (Variante B).
- **Kontur** 10 px in Tinte `#1A1D33` + leichter Schatten. Kein Kasten. So ist der Text auf Papier **und** auf Scan-Nacht lesbar.
- Mittig, Grundlinie y ≈ 1280 (A) / 1180 (B), max. Breite 830 px.
- **Ein Schlüsselwort pro Satz** in Sonnengelb (z. B. die Zahl oder das Überraschungswort).
- Wörter erscheinen mit kurzem „Pop“ (Skalierung 85 % → 100 % in 4 Frames). Kein Tipp-Effekt Buchstabe für Buchstabe.
- Rechtschreibung prüfen. Keine Emojis im Untertitel.

### 7.5 Grafikstil

- **Flache Vektor-Formen**, keine Fotos, kein 3D, keine Schatten-Verläufe.
- **Konturen 6–8 px** in Tinte (außen) bzw. 4–6 px in Scan-Grün (innen).
- Ecken leicht gerundet (Radius 16–24 px). Kreise und Kapseln bevorzugt.
- **Querschnitte:** gestrichelte Koralle-Linie zeigt, wo „geschnitten“ wird; dann klappt das Objekt auf oder der Scan fährt drüber.
- **Pfeile:** dick (10 px), mit runder Spitze, werden „gezeichnet“ (Linie wächst von Start zu Ziel).
- **Beschriftungen:** dünne Linie vom Teil zu einem Label in JetBrains Mono.
- **Figuren:** Wenn Menschen nötig sind, nur als einfache Silhouette/Hand/Umriss in Tinte – keine Gesichter mit Comic-Emotionen (die sind das Markenzeichen des Vorbilds). Gefühl zeigen wir über Bewegung (Zittern, Zusammenzucken) und Symbole.
- **Icons:** eigener, einheitlicher Satz (gleiche Linienstärke). Keine fremden Stock-Icons mischen.

### 7.6 Bewegungsregeln

| Regel | Wert |
|---|---|
| Rein-Bewegung | Ease-out, z. B. `cubic-bezier(0.22, 1, 0.36, 1)`, **8–12 Frames** |
| Raus-Bewegung | Ease-in, **6–8 Frames** (raus geht schneller als rein) |
| Überschwingen | Max. 5 % (kleiner „Federn“-Effekt), nur bei wichtigen Objekten |
| Scan-Balken | **14–18 Frames** von oben nach unten, Scan-Grün mit Glow (gilt immer; Thumbnail-Bild siehe Abschnitt 9) |
| Kamera | Nur 2D: Zoom (scale) und Verschieben (translate). Keine 3D-Drehungen, kein Wackeln. |
| Fokus | Immer bewegt sich **ein** Hauptding. Rest steht oder bewegt sich nur leicht (Atmen, 1–2 % Skalierung). |
| Übergänge | Schnitt, Wisch in Bewegungsrichtung oder Scan. Keine Überblendungen über 6 Frames, keine Effekt-Übergänge (Würfel, Sterne). |
| Zahlen | Zählen hoch (z. B. 0 → 180 °C) in 12–20 Frames. |

**Technik-Hinweis HyperFrames:** Alle Animationen müssen an der **Video-Zeit** hängen, nicht an der echten Uhr. Kein `Math.random()` ohne festen Startwert – sonst sieht jedes Rendering anders aus. Eine gemeinsame Vorlage (Farben als CSS-Variablen, Untertitel-Komponente, Scan-Effekt, Safe-Zone-Gitter zum Ein-/Ausschalten) wird einmal gebaut; jede Folge bekommt aber **eigene** Szenen und Grafiken.

### 7.7 Sound

- **Musik:** nur lizenzfrei mit klarer Erlaubnis (z. B. YouTube-Audio-Mediathek, gekaufte Lizenz). **Keine** Charts-Songs, keine „Trend-Sounds“ ohne Lizenz. Ruhiger, pulsierender Beat (ca. 100–120 BPM), ohne Gesang.
- **Soundeffekte** sind Teil der Marke:
  - Scan: kurzes, helles „Swiiip“ (immer derselbe Sound → Wiedererkennung).
  - Text-Pop: leises Klicken.
  - Pfeil zeichnen: kurzes „Whoosh“.
  - Aha-Moment: kleiner Akzent (Ding/Bass-Schlag).
- Effekte nie lauter als die Stimme. In Variante B (ohne Stimme) dürfen Effekte und Musik lauter sein.
- Lautheit am Ende: ca. −14 LUFS.

---

## 8. Titel-Formel

Aus der Analyse (2.5): kurz (ca. 6 Wörter), „Wie/Warum …“ oder „Der/Die/Das [Ding], das …“, **genau ein Emoji am Ende**.

**Regeln für Deutsch:**
- **5–8 Wörter**, max. ca. 45 Zeichen.
- Normale deutsche Groß-/Kleinschreibung (Jedes Wort groß wirkt im Deutschen falsch).
- **Genau ein Emoji am Ende.** Standard: 🤔 (Rätsel), 😮 (Staunen), 🤯 (krass), 😨 (Gefahr), 🤨 (komisch).
- Der Titel verrät die Frage, **nicht** die Antwort.
- Keine Clickbait-Lügen: Was der Titel verspricht, löst das Video ein.
- Beschreibung: 1–2 Sätze + **Quellen** + ggf. Kennzeichnung (das Vorbild lässt sie leer; wir nutzen sie für Vertrauen).

**Formeln:**

| Formel | Beispiel |
|---|---|
| Warum [du/dein X] [überraschendes Verb] | Warum deine Finger im Wasser schrumpeln 🤔 |
| Was [bei/in X] wirklich [passiert] | Was beim Fingerknacken wirklich knallt 😮 |
| Der/Die/Das [Ding], das [Unerwartetes] | Der Airbag, der schneller ist als dein Blinzeln 😱 |
| Warum [Ding] niemals [Eigenschaft] ist | Warum Flugzeugfenster niemals eckig sind 😨 |
| Wie [Ding] [Leistung] schafft | Wie ein Schlüssel winzige Stifte sortiert 🤔 |

---

## 9. Thumbnail-Stil

Bei Shorts sieht man das Thumbnail im Feed kaum; wichtig ist das **erste Bild** (analyse.md, 2.6). Darum:
- **Das erste Frame muss als Thumbnail funktionieren.**
- Als Thumbnail ein Standbild aus dem Video wählen (in der App), bevorzugt den **Moment mitten im Scan**: obere Hälfte schon grüne Innenansicht auf Scan-Nacht, untere Hälfte noch Papier-Ansicht, der Scan-Balken etwa auf Höhe y 1000–1200. Das ist unser wiedererkennbares Bild.
- **Entscheidung 02.12.2026 (Scan-Richtung):** Es gilt 7.6 – der Balken fährt **von oben nach unten**. Darum ist im Scan-Moment **oben** schon innen (Nacht/Grün) und **unten** noch außen (Papier). Grund: Lesen/Scannen von oben nach unten ist die natürliche Blickrichtung, der Effekt ist in Folge 1 so gebaut, und das Thumbnail funktioniert in beiden Richtungen gleich gut. Damit der Moment als Thumbnail trägt, zeigt die Innenseite die **Kontur des gleichen Objekts in Scan-Grün** (nicht nur leere Nacht) und das Koralle-Teil liegt sichtbar knapp über dem Balken.
- Das wichtige Teil in Koralle groß in der Mitte.
- Höchstens **1–3 Wörter** Text (der eingebrannte Untertitel reicht).
- Alles in der sicheren Zone (auch im Profil-Raster wird beschnitten).

---

## 10. Faktencheck-Regel

Ein Erklärkanal lebt von Vertrauen. Ein falscher Fakt in den Kommentaren kostet mehr als ein schwacher Hook.

1. **Jede Zahl, jedes Datum, jeder Name braucht eine Quelle.** Keine Quelle → raus aus dem Skript.
2. **Zwei unabhängige Quellen** für jede Zahl im Hook oder Titel.
3. **Gute Quellen:** Fachartikel (Studie), Universität, Behörde, Fachgesellschaft, Hersteller-Dokumentation, gute Lexika als Einstieg. **Schlechte Quellen:** andere Shorts, Fakten-Seiten ohne Belege, KI-Antworten ohne Quelle.
4. **Quellen-Tabelle pro Folge** im Projektordner (`folgen/<nr>/quellen.md`): Aussage → Quelle (Link) → geprüft am → von wem.
5. **Vorsichtig formulieren, wo die Forschung streitet.** („Forscher vermuten …“, „Eine Studie fand …, eine andere nicht.“) Eine offene Frage ist sogar ein guter Aha-Moment.
6. **Runden ehrlich:** „ca. 30 Millisekunden“ statt einer falschen Genauigkeit. Einheiten immer dazu.
7. **Körper-Themen:** keine Heilversprechen, keine Gesundheitstipps über das Belegte hinaus. Bei Gefahr-Themen nichts zeigen, was zum Nachmachen von etwas Gefährlichem anleitet.
8. Die wichtigsten Quellen kommen in die **Video-Beschreibung**.

---

## 11. Kennzeichnung synthetischer Inhalte

- **Flache Animation** ist erkennbar unecht. Nach den YouTube-Regeln (Stand: unser Wissen, vor Start in der YouTube-Hilfe nachlesen) muss klar unrealistischer Animations-Inhalt nicht als „verändert oder synthetisch“ markiert werden.
- **Kennzeichnen müssen wir** (Häkchen „Veränderte oder synthetische Inhalte“ beim Upload; auf TikTok das KI-Label), wenn:
  - KI-Bilder oder KI-Clips **realistisch** aussehen (z. B. echtes Foto-Look),
  - eine KI-Stimme wie eine **echte, bekannte Person** klingt (das machen wir grundsätzlich nicht),
  - ein echtes Ereignis nachgestellt wird und echt wirken könnte.
- **Unsere Haus-Regel (strenger als Pflicht):** Wenn eine KI-Stimme genutzt wird, steht in der Beschreibung: „Stimme: KI-generiert. Animation: eigene Produktion.“ Das schützt Vertrauen und passt zu den Transparenz-Regeln der EU (KI-Verordnung, Art. 50, gilt ab August 2026).
- Wenn KI beim Skript hilft: Fakten trotzdem selbst nach Regel 10 prüfen.

---

## 12. Monetarisierung: jede Folge eigenständig

YouTube bezahlt nur Kanäle, deren Videos **eigenständig und mit echter Arbeit** gemacht sind. Massenhaft gleiche Videos mit leicht anderem Text gelten als „nicht authentische / sich wiederholende Inhalte“ und werden nicht bezahlt (Bedingungen für das Partnerprogramm vor Start in der YouTube-Hilfe prüfen).

Darum:
- **Jede Folge hat ein eigenes Thema, eigenes Skript, eigene Grafiken und eigene Szenen.**
- Wiederverwendet werden dürfen nur **Werkzeuge**: Farben, Schriften, Untertitel-Komponente, Scan-Effekt, Sound-Logo. Das ist ein Stil, keine Kopie.
- **Kein** Recycling: keine Folge zweimal mit neuem Titel, keine Zusammenschnitte alter Folgen als „neue“ Folge, keine automatisch erzeugten Serien nach Schema F.
- Jede Folge bringt **neuen Wert**: eine eigene Erklärung, nicht nur vorgelesene Fakten.
- Kein fremdes Material (Clips, Bilder, Musik) ohne Lizenz.

---

## 13. Checkliste vor dem Upload

**Inhalt**
- [ ] Thema ist **nicht** vom Vorbild übernommen (Titel/Geschichte/Figur geprüft).
- [ ] Genau **eine** Frage, klar beantwortet.
- [ ] Jede Zahl/jeder Name in der Quellen-Tabelle, Hook-/Titel-Zahlen mit 2 Quellen.
- [ ] Unsichere Punkte vorsichtig formuliert.
- [ ] Nichts Gefährliches zum Nachmachen, keine Heilversprechen.

**Hook & Aufbau**
- [ ] Frame 1 zeigt schon Inhalt und Bewegung, kein Logo/Intro.
- [ ] Satz 1 ≤ 12 Wörter, überraschend, wenn möglich mit „du/dein“.
- [ ] Ohne Ton verständlich (Bild + Untertitel).
- [ ] Scan-Moment ist drin (ca. Sekunde 5–7).
- [ ] Aha/Wendung vor dem Ende, kein Abo-Aufruf, Schluss passt zum Anfang (Schleife).
- [ ] Länge 25–40 s (Ausnahme begründet).

**Tempo & Look**
- [ ] Alle 1–1,5 s etwas Neues, kein Stillstand > 1,5 s.
- [ ] Untertitel 1–3 Wörter (A) bzw. 2–5 Wörter (B), Rechtschreibung geprüft.
- [ ] Nur Palettenfarben, max. 4 pro Bild, Koralle nur für das Wichtigste.
- [ ] Nur die drei Schriften, lokal eingebunden.
- [ ] Nichts Wichtiges außerhalb der Safe Zone (Gitter einmal eingeschaltet geprüft).
- [ ] 1080 × 1920, 30 fps, MP4 H.264, ca. −14 LUFS.

**Ton**
- [ ] Musik und Effekte lizenziert, Lizenz notiert.
- [ ] Stimme klar verständlich, nicht von Musik überdeckt.

**Upload**
- [ ] Titel nach Formel, 5–8 Wörter, genau ein Emoji.
- [ ] Beschreibung mit 1–2 Sätzen + Quellen (+ KI-Hinweis, falls KI-Stimme).
- [ ] Kennzeichnung „synthetisch“ gesetzt, falls nach Abschnitt 11 nötig.
- [ ] Thumbnail-Frame gewählt (Scan-Moment: oben innen, unten außen, siehe 9).
- [ ] Folge ist eigenständig, kein Recycling (Abschnitt 12).
