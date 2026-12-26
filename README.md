# Secure multi-stage Dockerfile for Node.js

**Try it first, install later.** One click, nothing to install: GitHub builds three images and shows you the real numbers.

[🇬🇧 English](README.md) · [🇨🇳 中文](docs/lang/README.zh.md) · [🇪🇸 Español](docs/lang/README.es.md) · [🇮🇳 हिन्दी](docs/lang/README.hi.md) · [🇧🇷 Português](docs/lang/README.pt.md) · [🇷🇺 Русский](docs/lang/README.ru.md) · [🇯🇵 日本語](docs/lang/README.ja.md) · [🇫🇷 Français](docs/lang/README.fr.md) · [🇩🇪 Deutsch](docs/lang/README.de.md) · [🇰🇷 한국어](docs/lang/README.ko.md)

## 1. Test it (3 minutes, no install)

1. Open the **Actions** tab of this repository.
2. Choose **launchtest** in the left list.
3. Click **Run workflow**, then open the finished run and read the **Summary**.

The button needs write access to the repository. Without it, open the latest run (the test also runs every Monday) or fork the repository. The owner, members and collaborators can also comment `/launchtest` on any issue.

### What you get (real run, 26 Dec 2026)

| Image | Download | Unpacked | Runs as | npm inside | apk inside | CVEs critical / high |
|---|---:|---:|---:|:---:|:---:|:---:|
| Classic single stage, `node:26` | 445 MB | 1346 MB | root (UID 0) | yes | no | 14 / 126 |
| Single stage, `node:26-alpine` | 63 MB | 192 MB | root (UID 0) | yes | yes | 0 / 26 |
| **This repository** | **60 MB** | **170 MB** | **unprivileged (UID 1001)** | **no** | yes | **0 / 3** |

- **Weight:** 1176 MB less (87%) than the classic image once unpacked. Against the Alpine single stage the gain is 22 MB, from removing npm: Alpine does most of the work.
- **Security:** the process is not root and cannot rewrite its own code, npm and yarn are removed, install scripts are disabled, and `tini` handles signals. `apk`, the Alpine package manager, is still there.
- **CVEs:** known vulnerabilities found by [Grype](https://github.com/anchore/grype) that day. The count changes over time, and 0 would not mean the image is safe.

Every run measures again. Your numbers may differ slightly as base images are updated.

## 2. Install and use

You need Docker.

```sh
git clone https://github.com/dysmeles/secure-node-dockerfile.git
cd secure-node-dockerfile
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

The sample app answers on `http://localhost:3000/health`. To use the Dockerfile for your own app, replace `src/server.js` and the `build` script in `package.json`. The runtime stage runs `node dist/server.js`.

For a stricter run, with a read-only disk and no privileges:

```sh
docker run --rm -p 3000:3000 --read-only --tmpfs /tmp --cap-drop ALL --security-opt no-new-privileges node-health-app
```

The app cannot write inside `/app`. If yours needs to write files, use `/tmp` or a volume.

Handle `SIGTERM` in your app, as `src/server.js` does, so `docker stop` does not cut requests in progress.

`.dockerignore` keeps `.env`, `.npmrc` and key files out of the build. If you install from a private registry, pass your `.npmrc` as a [build secret](https://docs.docker.com/build/building/secrets/) instead of copying it.

## 3. What is inside

| Stage | Role |
|---|---|
| `deps` | Installs production dependencies only, scripts disabled |
| `build` | Installs dev dependencies and builds into `dist/` |
| `rootfs` | Prepares the system: adds `tini`, removes npm and yarn |
| `runtime` | Starts from scratch, copies the result, runs as user `nodejs` |

The base image is pinned by digest, and Dependabot is configured to propose updates.

## 4. Limits

- The sample app is intentionally tiny. Real apps weigh more.
- Install scripts are disabled: native modules that need them (`bcrypt` for example) may not work without changes.
- This reduces risk. It does not guarantee security: scan your final image and keep base images up to date.
- Security issues: see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE): you can use, change and distribute this project, including commercially, as long as you keep the copyright notice and the license text.
