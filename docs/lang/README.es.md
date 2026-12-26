# Dockerfile multi-stage seguro para Node.js

**Pruébalo primero, instálalo después.** Un clic, nada que instalar: GitHub construye tres imágenes y muestra los números reales.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> Solo la [versión en inglés](../../README.md) es la de referencia.

## 1. Probar (3 minutos, sin instalar)

1. Abre la pestaña **Actions** de este repositorio.
2. Elige **launchtest** en la lista de la izquierda.
3. Pulsa **Run workflow**, abre la ejecución terminada y lee el **Summary**.

El botón requiere permiso de escritura en el repositorio. Sin él, abre la última ejecución (la prueba también se ejecuta cada lunes) o haz un fork. El propietario, los miembros y los colaboradores también pueden comentar `/launchtest` en una issue.

### Resultado (ejecución real del 26 dic. 2026)

| Imagen | Descarga | Descomprimida | Se ejecuta como | npm dentro | apk dentro | CVE críticas / altas |
|---|---:|---:|---:|:---:|:---:|:---:|
| Una sola etapa clásica, `node:26` | 445 MB | 1346 MB | root (UID 0) | sí | no | 14 / 126 |
| Una sola etapa, `node:26-alpine` | 63 MB | 192 MB | root (UID 0) | sí | sí | 0 / 26 |
| **Este repositorio** | **60 MB** | **170 MB** | **usuario sin privilegios (UID 1001)** | **no** | sí | **0 / 3** |

- **Peso:** 1176 MB menos (87 %) una vez descomprimida, frente a la imagen clásica. Frente a Alpine de una etapa la ganancia es de 22 MB, gracias a quitar npm: es sobre todo Alpine lo que reduce la imagen.
- **Seguridad:** el proceso no es root y no puede reescribir su propio código, se eliminan npm y yarn, los scripts de instalación están desactivados y `tini` gestiona las señales. `apk`, el gestor de paquetes de Alpine, sigue presente.
- Cada ejecución mide de nuevo; tus cifras pueden variar ligeramente.

## 2. Instalar y usar

Necesitas Docker.

```sh
git clone https://github.com/dysmeles/secure-node-dockerfile.git
cd secure-node-dockerfile
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

La app de ejemplo responde en `http://localhost:3000/health`. Para tu propia app, sustituye `src/server.js` y el script `build` de `package.json`.

## 3. Contenido

| Etapa | Función |
|---|---|
| `deps` | Instala solo dependencias de producción, con scripts desactivados |
| `build` | Instala dependencias de desarrollo y compila en `dist/` |
| `rootfs` | Prepara el sistema: añade `tini`, elimina npm y yarn |
| `runtime` | Parte de cero, copia el resultado, se ejecuta como el usuario `nodejs` |

## 4. Límites

- La app de ejemplo es minúscula a propósito; una app real pesa más.
- Los scripts de instalación están desactivados: los módulos nativos que los necesitan (por ejemplo `bcrypt`) pueden no funcionar sin cambios.
- Reduce el riesgo pero no garantiza la seguridad: analiza tu imagen final y mantén actualizadas las imágenes base.
- Problemas de seguridad: consulta [SECURITY.md](../../SECURITY.md).

## Licencia

[MIT](../../LICENSE): puedes usar, modificar y distribuir este proyecto, también con fines comerciales, si conservas el aviso de copyright y el texto de la licencia.
