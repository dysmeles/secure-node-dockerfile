# Dockerfile multi-stage seguro para Node.js

**Teste primeiro, instale depois.** Um clique, nada para instalar: o GitHub constrói três imagens e mostra os números reais.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> Apenas a [versão em inglês](../../README.md) é a de referência.

## 1. Testar (3 minutos, sem instalar)

1. Abra a aba **Actions** deste repositório.
2. Escolha **launchtest** na lista à esquerda.
3. Clique em **Run workflow**, abra a execução concluída e leia o **Summary**.

O botão exige acesso de escrita ao repositório. Sem esse acesso, abra a última execução (o teste também roda toda segunda-feira) ou faça um fork. O proprietário, os membros e os colaboradores também podem comentar `/launchtest` em uma issue.

### Resultado (execução real de 26 dez. 2026)

| Imagem | Download | Descompactada | Executa como | npm dentro | apk dentro | CVEs críticas / altas |
|---|---:|---:|---:|:---:|:---:|:---:|
| Estágio único clássico, `node:26` | 445 MB | 1346 MB | root (UID 0) | sim | não | 14 / 126 |
| Estágio único, `node:26-alpine` | 63 MB | 192 MB | root (UID 0) | sim | sim | 0 / 26 |
| **Este repositório** | **60 MB** | **170 MB** | **usuário sem privilégios (UID 1001)** | **não** | sim | **0 / 3** |

- **Peso:** 1176 MB a menos (87%) depois de descompactada, em relação à imagem clássica. Contra o Alpine de estágio único o ganho é de 22 MB, graças à remoção do npm: é principalmente o Alpine que reduz a imagem.
- **Segurança:** o processo não é root e não pode reescrever o próprio código, npm e yarn são removidos, os scripts de instalação ficam desativados e o `tini` trata os sinais. O `apk`, gerenciador de pacotes do Alpine, continua presente.
- Cada execução mede novamente; seus números podem variar um pouco.

## 2. Instalar e usar

Você precisa do Docker.

```sh
git clone https://github.com/dysmeles/secure-node-dockerfile.git
cd secure-node-dockerfile
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

O app de exemplo responde em `http://localhost:3000/health`. Para o seu app, substitua `src/server.js` e o script `build` do `package.json`.

## 3. Conteúdo

| Estágio | Função |
|---|---|
| `deps` | Instala só as dependências de produção, com scripts desativados |
| `build` | Instala dependências de desenvolvimento e compila em `dist/` |
| `rootfs` | Prepara o sistema: adiciona `tini`, remove npm e yarn |
| `runtime` | Começa do zero, copia o resultado, executa como o usuário `nodejs` |

## 4. Limites

- O app de exemplo é minúsculo de propósito; um app real pesa mais.
- Os scripts de instalação ficam desativados: módulos nativos que precisam deles (por exemplo `bcrypt`) podem não funcionar sem ajustes.
- Isso reduz o risco, mas não garante segurança: analise sua imagem final e mantenha as imagens base atualizadas.
- Problemas de segurança: veja [SECURITY.md](../../SECURITY.md).

## Licença

[MIT](../../LICENSE): você pode usar, modificar e distribuir este projeto, inclusive para fins comerciais, mantendo o aviso de copyright e o texto da licença.
