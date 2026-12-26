# Sicheres Multi-Stage-Dockerfile für Node.js

**Erst testen, dann installieren.** Ein Klick, nichts zu installieren: GitHub baut drei Images und zeigt die echten Zahlen.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> Maßgeblich ist nur die [englische Version](../../README.md).

## 1. Testen (3 Minuten, ohne Installation)

1. Öffne den Tab **Actions** dieses Repositorys.
2. Wähle links **launchtest**.
3. Klicke **Run workflow**, öffne den fertigen Lauf und lies die **Summary**.

Der Button erfordert Schreibzugriff auf das Repository. Ohne diesen Zugriff öffne den letzten Lauf (der Test läuft auch jeden Montag) oder forke das Repository. Eigentümer, Mitglieder und Mitwirkende können auch `/launchtest` in einem Issue kommentieren.

### Ergebnis (echter Lauf vom 26. Dez. 2026)

| Image | Download | Entpackt | Läuft als | npm enthalten | apk enthalten | CVEs kritisch / hoch |
|---|---:|---:|---:|:---:|:---:|:---:|
| Klassisch einstufig, `node:26` | 445 MB | 1346 MB | root (UID 0) | ja | nein | 14 / 126 |
| Einstufig, `node:26-alpine` | 63 MB | 192 MB | root (UID 0) | ja | ja | 0 / 26 |
| **Dieses Repository** | **60 MB** | **170 MB** | **unprivilegierter Benutzer (UID 1001)** | **nein** | ja | **0 / 3** |

- **Gewicht:** entpackt 1176 MB weniger (87 %) als das klassische Image. Gegenüber einstufigem Alpine beträgt der Gewinn 22 MB, weil npm entfernt wird: Vor allem Alpine macht das Image klein.
- **Sicherheit:** Der Prozess läuft nicht als root und kann seinen eigenen Code nicht überschreiben, npm und yarn sind entfernt, Installationsskripte sind deaktiviert und `tini` verarbeitet Signale. `apk`, der Paketmanager von Alpine, bleibt vorhanden.
- Jeder Lauf misst neu; deine Zahlen können leicht abweichen.

## 2. Installieren und nutzen

Du brauchst Docker.

```sh
git clone https://github.com/dysmeles/secure-node-dockerfile.git
cd secure-node-dockerfile
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

Die Beispiel-App antwortet unter `http://localhost:3000/health`. Für deine eigene App ersetze `src/server.js` und das `build`-Skript in `package.json`.

## 3. Inhalt

| Stufe | Aufgabe |
|---|---|
| `deps` | Installiert nur Produktions-Abhängigkeiten, Skripte deaktiviert |
| `build` | Installiert Entwicklungs-Abhängigkeiten und baut nach `dist/` |
| `rootfs` | Bereitet das System vor: fügt `tini` hinzu, entfernt npm und yarn |
| `runtime` | Beginnt bei null, kopiert das Ergebnis, läuft als Benutzer `nodejs` |

## 4. Grenzen

- Die Beispiel-App ist absichtlich winzig; echte Apps sind größer.
- Installationsskripte sind deaktiviert: Native Module, die sie brauchen (zum Beispiel `bcrypt`), funktionieren ohne Anpassung möglicherweise nicht.
- Das senkt das Risiko, garantiert aber keine Sicherheit: Scanne dein finales Image und halte Basis-Images aktuell.
- Sicherheitslücken: siehe [SECURITY.md](../../SECURITY.md).

## Lizenz

[MIT](../../LICENSE): Du darfst dieses Projekt nutzen, ändern und weitergeben, auch kommerziell, solange der Copyright-Hinweis und der Lizenztext erhalten bleiben.
