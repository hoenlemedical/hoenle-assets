# hoenle-assets

Bilder rund um das Logo der Hoenle Medical GmbH: Hintergründe für Mac, Teams, iPhone und iPad, Logos in `png rgb/`, Bilder für Mails in `email/`.

## email/weihnachten

Saisonbild für die CodeTwo-Signatur im Dezember, 3600 × 1080 px, transparent, im Signaturfeld etwa 450 px breit. 2026 im Einsatz: `HM-Weihnachten-3-christbaumkugel.png`. Bausatz (Skripte, freigestellte Figuren aus Adobe Stock 36262930) im privaten Repo `hoenle-skripte` unter `signatur-weihnachten/` – die Figuren gehören nicht einzeln in dieses öffentliche Repo.

**Autoresponder Inventur/Betriebsruhe:** `HM-Autoresponder-Inventur-2026.png` (1240 × 641 px, in der Mail 620 px breit) – sprachfreier Comic aus dem Röhrenlager, Bausatz `hoenle-skripte/signatur-weihnachten/produktion.py` (Szene `roehren`). Die Mailvorlage bindet das Bild über die Raw-URL von GitHub ein.

## email/ostern

`HM-Autoresponder-Ostern-2027.png` – Ostereiersuche in der Produktion, Mailbild für den Oster-Autoresponder
(Vorlage `hoenle-skripte/signatur-weihnachten/autoresponder-ostern.html`, Entwurf).

## email/icons

Kleine Comic-Symbole (96 × 96 px, in der Mail 18–24 px) als Ersatz für Emojis: CodeTwo zerlegt Emojis im HTML zu „��“. Tannenbaum, Herz, Uhr, Mütze, Stern, Warnung, Werkzeug, Telefon, Funkeln. Erzeugt mit `hoenle-skripte/signatur-weihnachten/icons.py`.

## Teams-Raum (Beschilderung)

`TeamsRoom.html` ist die Quelle für die digitale Beschilderung im Teams-Raum Starnberg
(Teams Rooms Pro, „Default Signage“), live unter `https://assets.hoenlemedical.com/TeamsRoom.html`.
Die Seite zeigt `TeamsRoom-4k.png` (Logo, 3840 × 2160) bildschirmfüllend und lädt stündlich neu.

- **Kalender (seit 14.12.2026):** 1.–23.12. `TeamsRoom-Weihnachten-4k.png`. Betriebsruhe
  24.12.–3.1. und Gründonnerstag–Ostermontag: die Motive aus `teamsraum/` wechseln alle
  3 Minuten (Silvester/Neujahr mit Feuerwerk). Bayerische Feiertage (Dreikönig, 1. Mai,
  Himmelfahrt, Pfingsten, Fronleichnam, 15.8., 3.10., Allerheiligen): eigenes Motiv von zwei
  Tagen vorher bis zum Feiertag. Ostern rechnet die Seite selbst aus. Sonst das Logo.
  Fehlt ein Motiv auf dem Server, springt sie zum nächsten, zuletzt aufs Logo.
  **Vorschau eines Tages:** `TeamsRoom.html?datum=2027-05-01`.
- **Motive** (3840 × 2160, JPG, sprachfrei) im Stil des Alltagsbilds: Logo groß in der Mitte,
  darunter der Strich mit Figuren und Geräten, oben Deko. `teamsraum/weihnachten-*`, `ostern-*`,
  `feiertag-*`. Bausatz: `hoenle-skripte/signatur-weihnachten/teamsraum_logo.py`
  (`python3 teamsraum_logo.py ~/Projekte/hoenle-assets/teamsraum`).
  Kalender und Jahreszahlen stehen im Bild – jedes Jahr neu erzeugen.
- **Animiert (seit 14.12.2026):** Zu jedem Motiv gibt es `teamsraum/anim/<motiv>.svg` mit dezenten
  CSS-Schleifen (Schnee/Laub fällt, Kugeln und Eier pendeln, Figuren wippen, UV-Licht glimmt,
  Feuerwerk pulsiert; das Logo bleibt ruhig). Die Seite setzt das SVG inline ein, fehlt es, zeigt sie
  das JPG. Bilder darin liegen ausgelagert in `teamsraum/anim/bilder/`. Bausatz:
  `hoenle-skripte/signatur-weihnachten/animiert.py`. Hochladen: Workflow „Teams-Raum-Motive
  hochladen“ in hoenle-portals.
- **Einbettung:** Teams lädt die Seite im iFrame; `.htaccess` erlaubt das per CSP
  `frame-ancestors`. Ohne den Header zeigt das Gerät „Page not found“.
- **Deploy:** Ein Push lädt nichts hoch. Geänderte Dateien von Hand auf
  `assets.hoenlemedical.com` (All-Inkl) legen und danach mit `curl -sI` prüfen.

## 05_Mac_Jarvis

Entwürfe für den Hintergrund des Mac Studio (J.A.R.V.I.S.-Rechner), 5120 × 2880, Stand 26.12.2026: die Hintergründe
aus `01_Mac_Lockscreen`, ergänzt um das Jarvis-Zeichen (Ring, Skala, Segmente wie im App-Symbol). Neun Fassungen (1–5 auf den Vorlagen, 6–9 mit eigenem Hintergrund aus dem Skript),
`Uebersicht.jpg` zeigt sie nebeneinander. Erzeugt mit `python3 05_Mac_Jarvis/erzeugen.py` (Pillow, rsvg-convert) –
die Bilder nicht von Hand nachbessern. Noch keine Fassung ausgewählt.
Verteilt werden sie nur an den Mac Studio: `hoenle-intune/macos/scripts/MAC-Wallpaper-Jarvis.sh` lädt die Liste der
Dateien aus `05_Mac_Jarvis/dateien.txt` – wer eine Fassung ergänzt oder streicht, zieht die Liste nach (das Skript schreibt sie).
