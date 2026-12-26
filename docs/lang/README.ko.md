# Node.js용 안전한 멀티 스테이지 Dockerfile

**먼저 써 보고, 나중에 설치하세요.** 클릭 한 번, 설치할 것 없음: GitHub가 이미지 세 개를 빌드해 실제 수치를 보여 줍니다.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> [영어 버전](../../README.md)만이 기준입니다.

## 1. 테스트 (3분, 설치 불필요)

1. 이 저장소의 **Actions** 탭을 엽니다.
2. 왼쪽 목록에서 **launchtest**를 선택합니다.
3. **Run workflow**를 누르고, 끝난 실행을 열어 **Summary**를 확인합니다.

이 버튼을 쓰려면 저장소 쓰기 권한이 필요합니다. 권한이 없으면 최근 실행을 열거나(테스트는 매주 월요일에도 실행됩니다) 저장소를 포크하세요. 소유자, 멤버, 협업자는 이슈에 `/launchtest`라고 댓글을 달아도 됩니다.

### 결과 (2026년 12월 26일 실제 실행)

| 이미지 | 다운로드 | 압축 해제 후 | 실행 사용자 | npm 포함 | apk 포함 | CVE (심각 / 높음) |
|---|---:|---:|---:|:---:|:---:|:---:|
| 기존 단일 스테이지, `node:26` | 445 MB | 1346 MB | root (UID 0) | 있음 | 없음 | 14 / 126 |
| 단일 스테이지, `node:26-alpine` | 63 MB | 192 MB | root (UID 0) | 있음 | 있음 | 0 / 26 |
| **이 저장소** | **60 MB** | **170 MB** | **권한 없는 사용자 (UID 1001)** | **없음** | 있음 | **0 / 3** |

- **용량:** 압축 해제 후 기준으로 기존 이미지보다 1176MB 작습니다(87%). 단일 스테이지 Alpine과의 차이는 22MB이며 npm을 제거한 덕분입니다. 이미지를 작게 만드는 것은 주로 Alpine입니다.
- **보안:** 프로세스가 root로 실행되지 않고 자신의 코드를 고쳐 쓸 수 없으며, npm과 yarn을 제거했고, 설치 스크립트를 끄고, 시그널은 `tini`가 처리합니다. Alpine의 패키지 매니저 `apk`는 남아 있습니다.
- 실행할 때마다 다시 측정하므로 수치가 조금 다를 수 있습니다.

## 2. 설치와 사용

Docker가 필요합니다.

```sh
git clone https://github.com/dysmeles/secure-node-dockerfile.git
cd secure-node-dockerfile
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

예제 앱은 `http://localhost:3000/health`에서 응답합니다. 자신의 앱에 쓰려면 `src/server.js`와 `package.json`의 `build` 스크립트를 바꾸세요.

## 3. 구성

| 단계 | 역할 |
|---|---|
| `deps` | 프로덕션 의존성만 설치, 스크립트 비활성화 |
| `build` | 개발 의존성을 설치하고 `dist/`로 빌드 |
| `rootfs` | 시스템 준비: `tini` 추가, npm과 yarn 제거 |
| `runtime` | 빈 이미지에서 시작해 결과물을 복사하고 `nodejs` 사용자로 실행 |

## 4. 한계

- 예제 앱은 일부러 아주 작게 만들었습니다. 실제 앱은 더 큽니다.
- 설치 스크립트가 꺼져 있어, 이를 필요로 하는 네이티브 모듈(예: `bcrypt`)은 조정 없이는 동작하지 않을 수 있습니다.
- 위험을 줄여 줄 뿐 보안을 보장하지는 않습니다. 최종 이미지를 스캔하고 베이스 이미지를 최신으로 유지하세요.
- 보안 문제: [SECURITY.md](../../SECURITY.md)를 보세요.

## 라이선스

[MIT](../../LICENSE): 저작권 표시와 라이선스 문구를 유지하면 상업적 용도를 포함해 자유롭게 사용, 수정, 배포할 수 있습니다.
