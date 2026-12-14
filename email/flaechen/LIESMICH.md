# Flächen für Mails

`kasten-f7f8fa.png` – Fläche des Hausformat-Kastens (`#F7F8FA`) als Bild.

Outlook für Mac färbt im Dunkelmodus Hintergrundfarben um, lässt die Navy-Schrift aber
stehen – der Kasten wird unlesbar. Bilder färbt es nicht um. Deshalb trägt der Kasten in
Mails zusätzlich `background-image` mit dieser Datei; `bgcolor` bleibt als Rückfall für
Programme, die keine Hintergrundbilder laden. Erster Einsatz: `hoenle-intune`,
`tools/runbook-mac-update-hinweis.ps1` (14.12.2026).
