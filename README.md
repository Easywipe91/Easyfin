# Easyfin

Schlanke Jellyfin-App für Fire TV im lila Look. Easyfin ist ein inoffizieller Umbau von
[jellyfin-androidtv](https://github.com/jellyfin/jellyfin-androidtv) (GPL-2.0) und gehört nicht zum Jellyfin-Projekt.

## Installieren

In der App **Downloader** auf dem Fire TV diese Adresse öffnen:

    github.com/Easywipe91/Easyfin/releases/latest/download/Easyfin.apk

## Aufbau

| Datei | Zweck |
| --- | --- |
| `UPSTREAM` | Version der offiziellen App, auf der Easyfin aufbaut |
| `VERSION` | Easyfin-Version. Erhöhen und auf `main` pushen erzeugt ein neues Release |
| `patches/easyfin.patch` | Alle Änderungen gegenüber der offiziellen App |

Das Secret `EASYFIN_KEY` enthält den Signaturschlüssel (PKCS12, Base64). Geht er verloren, muss Easyfin für das
nächste Update einmal deinstalliert werden.

## Unterschiede zum Original

- Lila Farbschema, Verlauf statt Schwarz, eigene Bänder hinter den Startseiten-Reihen
- Staffeln stehen auf Serienseiten ganz oben, Besetzung als runde Bilder
- Hintergrundbilder in passender Größe, nur eines pro Titel, erst nach kurzer Pause geladen
- Nur 32-Bit-ARM (alle Fire-TV-Sticks) sowie Deutsch und Englisch, dadurch kleinere APK
