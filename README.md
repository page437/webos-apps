# Apps für LG-Fernseher (webOS)

Eine Adresse für alle Apps im [Homebrew Channel](https://github.com/webosbrew/webos-homebrew-channel):

```text
https://raw.githubusercontent.com/page437/webos-apps/main/repo.json
```

1. Am Fernseher den **Homebrew Channel** öffnen und oben rechts in die Einstellungen gehen.
2. **Add repository** wählen und die Adresse eintragen.
3. Zurück zur App-Liste. Dort lassen sich die Apps installieren und später aktualisieren.

| App | Was sie macht |
|---|---|
| [Exit-Game](https://github.com/page437/webos-exit-game) | Exit-Games auf dem Fernseher, die Handys sind die Spielgeräte |
| [Webradio](https://github.com/page437/webos-webradio) | Radiosender nach Genre, Suche und Favoriten |
| [Neustart](https://github.com/page437/webos-neustart) | zeigt, wie der Fernseher gestartet ist, und startet ihn normal oder abgesichert neu (braucht Root) |
| [YouTube Cobalt AdFree](https://github.com/page437/youtube-webos-cobalt-adfree) | erweiterte Fassung der App von [RF1705](https://github.com/RF1705/youtube-webos-cobalt-adfree). Sie ersetzt eine vorhandene YouTube-AdFree-App mit derselben Kennung. |

**Neue Kennungen:** Exit-Game (ab 0.5.0), Webradio (ab 1.6.0) und Neustart (ab 1.2.0) heißen intern jetzt `io.github.page437.…` statt `de.drs.…`. Der Fernseher hält sie deshalb für neue Apps: neu installieren und die alten löschen. Favoriten und Kacheln im Webradio wandern nicht von selbst mit.

Alles wurde auf einem Fernseher mit webOS 6 benutzt. Inoffiziell, ohne Verbindung zu LG, Google oder YouTube.

*Exit-Game, Webradio und Neustart created by page437 with [claude.ai](https://claude.ai), YouTube-Fassung extended by page437 with claude.ai.*

## Neue Version eintragen

Adresse der `.ipk` in `apps.json` ändern, `python3 build-repo.py` ausführen und `repo.json` mit hochladen. Das Skript prüft Kennung, Version und Prüfsumme. Der Kurztext für den Store steht in `apps.json` (`description`), die ausführliche Beschreibung in `descriptions/`.
