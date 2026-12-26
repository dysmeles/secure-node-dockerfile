# Dockerfile multi-stage sécurisé pour Node.js

**Essayez d'abord, installez ensuite.** Un clic, rien à installer : GitHub construit trois images et affiche les vrais chiffres.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> Version anglaise : seule la [version anglaise](../../README.md) fait foi.

## 1. Tester (3 minutes, sans installation)

1. Ouvrez l'onglet **Actions** de ce dépôt.
2. Choisissez **launchtest** dans la liste de gauche.
3. Cliquez sur **Run workflow**, ouvrez l'exécution terminée et lisez le **Summary**.

Le bouton demande un accès en écriture au dépôt. Sans cet accès, ouvrez la dernière exécution (le test tourne aussi chaque lundi) ou forkez le dépôt. Le propriétaire, les membres et les collaborateurs peuvent aussi commenter `/launchtest` sur une issue.

### Résultat (exécution réelle du 26 déc. 2026)

| Image | Téléchargement | Décompressée | Tourne en tant que | npm dedans | apk dedans | CVE critiques / élevées |
|---|---:|---:|---:|:---:|:---:|:---:|
| Mono-étage classique, `node:26` | 445 MB | 1346 MB | root (UID 0) | oui | non | 14 / 126 |
| Mono-étage, `node:26-alpine` | 63 MB | 192 MB | root (UID 0) | oui | oui | 0 / 26 |
| **Ce dépôt** | **60 MB** | **170 MB** | **utilisateur non privilégié (UID 1001)** | **non** | oui | **0 / 3** |

- **Poids :** 1 176 Mo de moins (87 %) une fois décompressée, par rapport à l'image classique. Face à l'Alpine mono-étage, le gain est de 22 Mo, grâce au retrait de npm : c'est surtout Alpine qui allège l'image.
- **Sécurité :** le processus n'est pas root et ne peut pas réécrire son propre code, npm et yarn sont retirés, les scripts d'installation sont désactivés et `tini` gère les signaux. `apk`, le gestionnaire de paquets d'Alpine, reste présent.
- Chaque exécution mesure à nouveau ; vos chiffres peuvent différer légèrement.

## 2. Installer et utiliser

Docker est nécessaire.

```sh
git clone https://github.com/dysmeles/secure-node-dockerfile.git
cd secure-node-dockerfile
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

L'application d'exemple répond sur `http://localhost:3000/health`. Pour votre propre application, remplacez `src/server.js` et le script `build` de `package.json`.

## 3. Contenu

| Étape | Rôle |
|---|---|
| `deps` | Installe uniquement les dépendances de production, scripts désactivés |
| `build` | Installe les dépendances de développement et construit dans `dist/` |
| `rootfs` | Prépare le système : ajoute `tini`, retire npm et yarn |
| `runtime` | Repart de zéro, copie le résultat, tourne sous l'utilisateur `nodejs` |

## 4. Limites

- L'application d'exemple est volontairement minuscule ; une vraie application pèse plus.
- Les scripts d'installation sont désactivés : les modules natifs qui en ont besoin (`bcrypt` par exemple) peuvent ne pas fonctionner sans adaptation.
- Cela réduit le risque mais ne garantit pas la sécurité : analysez votre image finale et mettez à jour les images de base.
- Failles de sécurité : voir [SECURITY.md](../../SECURITY.md).

## Licence

[MIT](../../LICENSE) : vous pouvez utiliser, modifier et distribuer ce projet, y compris à des fins commerciales, en conservant la mention de copyright et le texte de la licence.
