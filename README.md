# hoenle-assets

Bilder rund um das Logo der Hoenle Medical GmbH: Hintergründe für Mac, Teams, iPhone und iPad, Logos in `png rgb/`, Bilder für Mails in `email/`.

## email/weihnachten

Saisonbild für die CodeTwo-Signatur im Dezember, 3600 × 1080 px, transparent, im Signaturfeld etwa 450 px breit. 2026 im Einsatz: `HM-Weihnachten-3-christbaumkugel.png`. Bausatz (Skripte, freigestellte Figuren aus Adobe Stock 36262930) im privaten Repo `hoenle-skripte` unter `signatur-weihnachten/` – die Figuren gehören nicht einzeln in dieses öffentliche Repo.

**Autoresponder Inventur/Betriebsruhe:** `HM-Autoresponder-Inventur-2026.png` (1240 × 641 px, in der Mail 620 px breit) – sprachfreier Comic aus dem Röhrenlager, Bausatz `hoenle-skripte/signatur-weihnachten/produktion.py` (Szene `roehren`). Die Mailvorlage bindet das Bild über die Raw-URL von GitHub ein.

## email/icons

Kleine Comic-Symbole (96 × 96 px, in der Mail 18–24 px) als Ersatz für Emojis: CodeTwo zerlegt Emojis im HTML zu „��“. Tannenbaum, Herz, Uhr, Mütze, Stern, Warnung, Werkzeug, Telefon, Funkeln. Erzeugt mit `hoenle-skripte/signatur-weihnachten/icons.py`.

## Teams-Raum (Beschilderung)

`TeamsRoom.html` ist die Quelle für die digitale Beschilderung im Teams-Raum Starnberg
(Teams Rooms Pro, „Default Signage“), live unter `https://assets.hoenlemedical.com/TeamsRoom.html`.
Die Seite zeigt `TeamsRoom-4k.png` (Logo, 3840 × 2160) bildschirmfüllend und lädt stündlich neu.

- **Weihnachten:** vom 1. Dezember bis 6. Januar zeigt sie automatisch
  `TeamsRoom-Weihnachten-4k.png`, danach wieder das Logo. Fehlt das Weihnachtsbild,
  fällt sie auf das Logo zurück. Bausatz: `hoenle-skripte/signatur-weihnachten/teamsraum.py`.
- **Einbettung:** Teams lädt die Seite im iFrame; `.htaccess` erlaubt das per CSP
  `frame-ancestors`. Ohne den Header zeigt das Gerät „Page not found“.
- **Deploy:** Ein Push lädt nichts hoch. Geänderte Dateien von Hand auf
  `assets.hoenlemedical.com` (All-Inkl) legen und danach mit `curl -sI` prüfen.
